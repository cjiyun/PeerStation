import httpx
import logging
from pydantic import ValidationError
from typing import List, Optional
from app.config.settings import settings
from app.model.schemas import RecommendationDataResponse

logger = logging.getLogger(__name__)


class CourseServiceClient:
    """
    Course Service REST 클라이언트
    - 추천 계산에 필요한 수강 자료와 후보 조회
    """

    def __init__(self):
        self.base_url = settings.course_service_url

    async def get_recommendation_data(
        self, enrolled_course_ids: List[int]
    ) -> Optional[RecommendationDataResponse]:
        url = f"{self.base_url}/api/courses/internal/recommendation-data"
        try:
            async with httpx.AsyncClient(timeout=5.0) as client:
                response = await client.post(
                    url, json={"enrolledCourseIds": enrolled_course_ids}
                )
                response.raise_for_status()
            return RecommendationDataResponse(**response.json())
        except (httpx.HTTPError, ValidationError, ValueError, TypeError) as e:
            logger.error(f"[CourseClient] 추천 데이터 조회 실패 - error: {e}")
            return None


course_client = CourseServiceClient()
