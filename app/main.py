from fastapi import FastAPI
from app.routes.analyze import router


app = FastAPI(
    title="Codex AI Support API",
    version="1.0"
)


@app.get("/health")
def health():

    return {
        "status":"ok"
    }


app.include_router(router)