import httpx
import logging
from pydantic import ValidationError
from typing import List, Optional
from app.config.settings import settings
from app.model.schemas import CourseResponse

logger = logging.getLogger(__name__)


class CourseServiceClient:
    """
    Course Service REST 클라이언트
    - 전체 강의 목록 조회
    """

    def __init__(self):
        self.base_url = settings.course_service_url

    async def get_all_courses(self) -> Optional[List[CourseResponse]]:
        """
        GET /courses - 전체 강의 목록 조회
        수강 이력이 없는 신규 사용자 추천용
        """
        url = f"{self.base_url}/api/courses"
        try:
            async with httpx.AsyncClient(timeout=5.0) as client:
                response = await client.get(url)
                response.raise_for_status()
            payload = response.json()
            courses = payload.get("data", []) if isinstance(payload, dict) else payload
            return [CourseResponse(**c) for c in courses]
        except (httpx.HTTPError, ValidationError, ValueError, TypeError) as e:
            logger.error(f"[CourseClient] 전체 강의 조회 실패 - error: {e}")
            return None


course_client = CourseServiceClient()
