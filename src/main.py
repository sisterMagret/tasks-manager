from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routes import employee, task


def get_application():
    """Create and configure FastAPI application."""
    app = FastAPI(
        title="Task Assignment API",
        description="A simple task assignment API where managers can assign tasks to employees.",
        version="1.0.0",
        docs_url="/",
    )

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(task.router)
    app.include_router(employee.router)

    @app.get("/health")
    async def health_check():
        return {"status": "ok"}

    return app


app = get_application()
