from fastapi import APIRouter
from app.services.stats_service import get_stats

router = APIRouter()

@router.get("/stats/{bot_id}")
def stats(bot_id: str):
    return get_stats(bot_id)