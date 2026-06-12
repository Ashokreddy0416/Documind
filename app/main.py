from fastapi import FastAPI

app = FastAPI(
    title="DocuMind",
    description="Agentic RAG + GraphRAG platform for legal/financial PDFs",
    version="0.1.0",
)


@app.get("/health")
async def health_check() -> dict[str, str]:
    """Liveness probe: confirms the API process is up."""
    return {"status": "ok"}
