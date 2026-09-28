import logging
from fastapi import APIRouter, Depends, HTTPException, status
from app.config.security import verify_token
from app.model.schemas import RecommendResponse
from app.service.recommend_service import recommend_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/recommend", tags=["recommend"])


def get_authenticated_user_id(token_payload: dict) -> int:
    for claim in ("userId", "user_id", "sub"):
        try:
            return int(token_payload.get(claim))
        except (TypeError, ValueError):
            continue
    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="토큰에서 사용자 ID를 확인할 수 없습니다",
    )


@router.get("/{user_id}", response_model=RecommendResponse)
async def get_recommendations(
    user_id: int,
    token_payload: dict = Depends(verify_token)
):
    """
    GET /recommend/{userId} - 사용자 기반 강의 추천

    추천 규칙:
    - 수강 이력 있음: 모든 관심 카테고리의 미수강 강의를 균형 있게 추천
    - 수강 이력 없음: 전체 인기 강의 추천
    """
    if get_authenticated_user_id(token_payload) != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="다른 사용자의 추천 결과에 접근할 수 없습니다",
        )

    logger.info(f"[Router] 추천 요청 - userId: {user_id}")
    return await recommend_service.get_recommendations(user_id)


@router.get("/health", include_in_schema=False)
async def health_check():
    return {"status": "UP", "service": "recommend-service"}
