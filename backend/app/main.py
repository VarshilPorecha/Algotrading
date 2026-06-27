from fastapi import FastAPI
from app.config.settings import settings

app = FastAPI(
    title="Algorithmic Trading Platform API",
    version="1.0.0",
    description="Enterprise-grade algorithmic trading automation platform."
)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": app.version}
