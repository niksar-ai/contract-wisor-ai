from fastapi import APIRouter

from doc2json.api.routes.transactions import router as transactions_router
from doc2json.api.routes.ai_router import router as ai_router
from doc2json.api.routes.health import router as health_router

router = APIRouter()

router.include_router(transactions_router, prefix="/transactions")
router.include_router(ai_router, prefix="/ai")
router.include_router(health_router, prefix="/health")
