from fastapi import FastAPI
from app.controllers import review_controller, analytics_controller

app = FastAPI( title="AI Product Review Analyzer" )

app.include_router(review_controller.router)
app.include_router(analytics_controller.router)