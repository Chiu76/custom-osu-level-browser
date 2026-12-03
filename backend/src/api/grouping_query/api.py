from fastapi import APIRouter

from common.db import AsyncSessionMaker
from .repositories import GroupingQueryRepository

from .schemas import GroupingQueryRequest, GroupingQueryResponse


router = APIRouter()


@router.post('/api/grouping_query')
async def query(request: GroupingQueryRequest) -> GroupingQueryResponse:
    async with AsyncSessionMaker() as session:
        rows = await GroupingQueryRepository.query(request, session)

    return GroupingQueryResponse(
        rows=rows,
        grouping_type=request.grouping_type,
    )
