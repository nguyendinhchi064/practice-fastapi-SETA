from fastapi import FastAPI
from src.utils.db_utils import Base, engine
from src.api.main_router import router as main_router
from prometheus_fastapi_instrumentator import Instrumentator

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(main_router)

Instrumentator().instrument(app).expose(app, endpoint="/metrics")
