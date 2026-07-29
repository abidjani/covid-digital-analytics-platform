from fastapi import FastAPI
from app.api import router

app = FastAPI(
    title="COVID Digital Analytics API",
    description="API for COVID-19 Data Integration and Analytics Platform",
    version="1.0.0",
      debug=True
)

app.include_router(router)
