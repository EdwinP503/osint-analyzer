from fastapi import FastAPI
from app.api.routes import router


app = FastAPI(title="OSINT Analyzer")


app.include_router(router)