from fastapi import FastAPI

from app.routers import vector_route

def create_app():
    app = FastAPI(
        title="Recrutement API",
        version="1.0.0",
    )
    # register routers
    app.include_router(vector_route.router, prefix="/vectors", tags=["vectors"])

    return app

app = create_app()

