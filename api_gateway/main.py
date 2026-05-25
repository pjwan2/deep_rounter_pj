from fastapi import FastAPI
import uvicorn

app = FastAPI(
    title="DeepRouter API Gateway",
    description="Enterprise-grade Multi-LLM Routing Gateway",
    version="0.1.0",
)

@app.get("/health")
async def health_check():
    """
    Cloud-native health probe: Used by Kubernetes/Docker to verify gateway liveness.
    """
    return {
        "status": "healthy", 
        "version": "0.1.0", 
        "routing_engine": "initializing"
    }

if __name__ == "__main__":
    # Launch the ASGI server using Uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)