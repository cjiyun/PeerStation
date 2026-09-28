import unittest
from decimal import Decimal
from unittest.mock import AsyncMock

from fastapi import HTTPException
from app.model.schemas import EnrollmentHistoryResponse, RecommendationDataResponse
from app.model.schemas import CourseCategory, CourseResponse
from app.service.recommend_service import RecommendService


def course(course_id, category, enrollment_count, status="ACTIVE"):
    return CourseResponse(
        id=course_id,
        title=f"course-{course_id}",
        category=category,
        price=Decimal("0"),
        instructorId=1,
        enrollmentCount=enrollment_count,
        status=status,
    )


class RecommendServiceTest(unittest.TestCase):
    def setUp(self):
        self.service = RecommendService()

    def test_balances_all_enrolled_categories_and_excludes_active_courses(self):
        courses = [
            course(1, CourseCategory.BACKEND, 100),
            course(2, CourseCategory.BACKEND, 90),
            course(3, CourseCategory.DEVOPS, 80),
            course(4, CourseCategory.BACKEND, 70),
            course(5, CourseCategory.DEVOPS, 60),
            course(6, CourseCategory.BACKEND, 50),
            course(7, CourseCategory.DEVOPS, 40),
        ]

        recommended, categories = self.service._rank_personalized(
            courses, {1, 3}
        )

        self.assertEqual([2, 5, 4, 7, 6], [item.id for item in recommended])
        self.assertEqual(
            [CourseCategory.BACKEND, CourseCategory.DEVOPS], categories
        )
        self.assertTrue({1, 3}.isdisjoint(item.id for item in recommended))

    def test_tied_categories_have_deterministic_order(self):
        courses = [
            course(1, CourseCategory.DEVOPS, 0),
            course(2, CourseCategory.BACKEND, 0),
            course(3, CourseCategory.DEVOPS, 10),
            course(4, CourseCategory.BACKEND, 10),
        ]

        recommended, categories = self.service._rank_personalized(
            courses, {1, 2}
        )

        self.assertEqual([CourseCategory.BACKEND, CourseCategory.DEVOPS], categories)
        self.assertEqual([4, 3], [item.id for item in recommended])

    def test_popular_fallback_excludes_inactive_and_enrolled_courses(self):
        courses = [
            course(1, CourseCategory.BACKEND, 100),
            course(2, CourseCategory.DEVOPS, 90, status="INACTIVE"),
            course(3, CourseCategory.OTHER, 80),
        ]

        response = self.service._popular_fallback(7, courses, {1})

        self.assertEqual([3], [item.id for item in response.recommendedCourses])
        self.assertEqual([], response.basedOnCategories)


class RecommendServiceFlowTest(unittest.IsolatedAsyncioTestCase):
    async def test_returns_503_when_upstream_data_fails(self):
        service = RecommendService()
        service._load_inputs = AsyncMock(return_value=(None, []))

        with self.assertRaises(HTTPException) as error:
            await service.get_recommendations(7)

        self.assertEqual(503, error.exception.status_code)

    async def test_empty_history_is_valid_and_returns_popular_courses(self):
        service = RecommendService()
        service._load_inputs = AsyncMock(return_value=(
            EnrollmentHistoryResponse(userId=7, activeCourseIds=[]),
            RecommendationDataResponse(
                enrolledCourses=[],
                candidateCourses=[],
                popularCourses=[course(1, CourseCategory.BACKEND, 10)],
            ),
        ))

        response = await service.get_recommendations(7)

        self.assertEqual([1], [item.id for item in response.recommendedCourses])

    async def test_no_personalized_candidates_returns_popular_courses(self):
        service = RecommendService()
        service._load_inputs = AsyncMock(return_value=(
            EnrollmentHistoryResponse(userId=7, activeCourseIds=[1]),
            RecommendationDataResponse(
                enrolledCourses=[course(1, CourseCategory.BACKEND, 10)],
                candidateCourses=[],
                popularCourses=[course(2, CourseCategory.DEVOPS, 20)],
            ),
        ))

        response = await service.get_recommendations(7)

        self.assertEqual([2], [item.id for item in response.recommendedCourses])


if __name__ == "__main__":
    unittest.main()
