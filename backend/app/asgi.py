from fastapi import FastAPI

from app.users import router as users_router
from app.core.lifespan import lifespan

app = FastAPI(lifespan=lifespan)

app.include_router(router=users_router, prefix="/users", tags=["users"])