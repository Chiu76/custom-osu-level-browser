from fastapi import APIRouter

from common.db import AsyncSessionMaker
from .repositories import ScoreQueryRepository

from .schemas import ScoreQueryRequest, ScoreQueryResponse


router = APIRouter()


@router.post('/api/score_query')
async def query(request: ScoreQueryRequest) -> ScoreQueryResponse:
    async with AsyncSessionMaker() as session:
        rows = await ScoreQueryRepository.query(request, session)

    return ScoreQueryResponse(
        rows=rows,
        count=len(rows),
    )
