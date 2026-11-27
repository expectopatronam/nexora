from fastapi import FastAPI

app = FastAPI(title="Nexora API", description="AI Video Gen", version="0.1.0")


@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "healthy", "service": "nexora api"}
