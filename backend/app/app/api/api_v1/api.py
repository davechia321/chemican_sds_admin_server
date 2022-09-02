from fastapi import APIRouter

from app.api.api_v1.endpoints import login, users, utils, stripe, company

api_router = APIRouter()
api_router.include_router(login.router, tags=["login"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(utils.router, prefix="/utils", tags=["utils"])
api_router.include_router(stripe.router, prefix="/stripe", tags=["stripe"])
api_router.include_router(company.router, prefix="/companies", tags=["companies"])
