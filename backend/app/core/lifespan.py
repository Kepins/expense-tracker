from contextlib import asynccontextmanager
from fastapi import FastAPI

from .settings import get_settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    get_settings()
    yield