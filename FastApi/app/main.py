from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import vector_route

def create_app():
    app = FastAPI(
        title="Recrutement API",
        version="1.0.0",
    )
    origins = [
    "http://localhost:5173",
    ]
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,  # or ["*"] for testing
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    # register routers
    app.include_router(vector_route.router, prefix="/vectors", tags=["vectors"])

    return app

app = create_app()

