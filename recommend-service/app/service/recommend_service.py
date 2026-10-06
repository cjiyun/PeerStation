import logging
from collections import Counter
from typing import Dict, List, Set, Tuple
from fastapi import HTTPException, status

from app.client.course_client import course_client
from app.client.enrollment_client import enrollment_client
from app.model.schemas import CourseCategory, CourseResponse, RecommendResponse

logger = logging.getLogger(__name__)


class RecommendService:
    """
    규칙 기반 강의 추천 서비스

    추천 규칙:
    1. 사용자의 ACTIVE 강의 카테고리별 선호도 집계
    2. 모든 관심 카테고리의 미수강 강의를 인기순으로 정렬
    3. 선호 카테고리 순으로 한 개씩 순환 선택해 다양성 확보
    4. 수강 이력 또는 후보가 없으면 전체 미수강 강의 중 인기순 반환
    """

    MAX_RECOMMEND_COUNT = 5  # 최대 추천 강의 수

    async def get_recommendations(self, user_id: int) -> RecommendResponse:
        logger.info(f"[RecommendService] 추천 시작 - userId: {user_id}")

        history, recommendation_data = await self._load_inputs(user_id)
        if history is None or recommendation_data is None:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="추천에 필요한 데이터를 불러오지 못했습니다",
            )
        active_course_ids = set(history.activeCourseIds)
        courses = (
            recommendation_data.enrolledCourses
            + recommendation_data.candidateCourses
        )

        recommended, categories = self._rank_personalized(
            courses, active_course_ids
        )
        if not recommended:
            return self._popular_fallback(
                user_id, recommendation_data.popularCourses, active_course_ids
            )

        logger.info(
            "[RecommendService] 추천 완료 - userId: %s, categories: %s, count: %s",
            user_id,
            [category.value for category in categories],
            len(recommended),
        )

        return RecommendResponse(
            userId=user_id,
            recommendedCourses=recommended,
            basedOnCategory=categories[0],
            basedOnCategories=categories,
            message=f"{', '.join(c.value for c in categories)} 카테고리 기반 추천 강의입니다"
        )

    async def _load_inputs(self, user_id: int):
        history = await enrollment_client.get_enrollment_history(user_id)
        if history is None:
            return None, None
        recommendation_data = await course_client.get_recommendation_data(
            history.activeCourseIds
        )
        return history, recommendation_data

    def _rank_personalized(
        self,
        all_courses: List[CourseResponse],
        active_course_ids: Set[int],
    ) -> Tuple[List[CourseResponse], List[CourseCategory]]:
        course_map = {c.id: c for c in all_courses}
        categories = [
            course_map[cid].category
            for cid in active_course_ids
            if cid in course_map
        ]
        if not categories:
            return [], []

        counts = Counter(categories)
        ranked_categories = sorted(
            counts,
            key=lambda category: (-counts[category], category.value),
        )
        candidates: Dict[CourseCategory, List[CourseResponse]] = {
            category: sorted(
                (
                    course for course in all_courses
                    if course.status == "ACTIVE"
                    and course.id not in active_course_ids
                    and course.category == category
                ),
                key=lambda course: (-course.enrollmentCount, course.id),
            )
            for category in ranked_categories
        }

        recommended: List[CourseResponse] = []
        while len(recommended) < self.MAX_RECOMMEND_COUNT:
            added = False
            for category in ranked_categories:
                if candidates[category]:
                    recommended.append(candidates[category].pop(0))
                    added = True
                    if len(recommended) == self.MAX_RECOMMEND_COUNT:
                        break
            if not added:
                break

        used_categories = [
            category
            for category in ranked_categories
            if any(course.category == category for course in recommended)
        ]
        return recommended, used_categories

    def _popular_fallback(
        self,
        user_id: int,
        all_courses: List[CourseResponse],
        exclude_ids: Set[int],
    ) -> RecommendResponse:
        logger.info("[RecommendService] 인기 강의 fallback - userId: %s", user_id)
        popular = sorted(
            (
                course for course in all_courses
                if course.status == "ACTIVE" and course.id not in exclude_ids
            ),
            key=lambda course: (-course.enrollmentCount, course.id),
        )[:self.MAX_RECOMMEND_COUNT]

        return RecommendResponse(
            userId=user_id,
            recommendedCourses=popular,
            basedOnCategory=None,
            basedOnCategories=[],
            message="인기 강의 추천입니다"
        )


recommend_service = RecommendService()
