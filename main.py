from fastapi import FastAPI
from routes import router

app = FastAPI(title="API RESTful padrão - Uniformidade, Stateless, Cache")

app.include_router(router, prefix="/users", tags=["users"])
