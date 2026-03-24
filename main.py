from fastapi import FastAPI

from api.routes.payments import router

from api.error_handlers import (
    register_exception_handlers,
)

from infrastructure.db import Base, engine

app = FastAPI()

Base.metadata.create_all(engine)

register_exception_handlers(app)

app.include_router(router)
