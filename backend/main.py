"""Falcon API entry point."""

from fastapi import FastAPI

app = FastAPI(
    title="Falcon",
    description="Production-grade SaaS platform",
    version="0.1.0",
)


@app.get("/health")
async def health_check() -> dict[str, str]:
    """Health check endpoint for load balancers and orchestrators."""
    return {"status": "ok"}
