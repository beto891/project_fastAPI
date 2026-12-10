from fastapi import FastAPI

from src.project_api.routes.user_routes import user_router

app = FastAPI()
app.include_router(user_router)
