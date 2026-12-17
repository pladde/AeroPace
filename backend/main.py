from fastapi import FastAPI
from backend.routes import router

app = FastAPI(title="AeroPace API")
app.include_router(router)


@app.get("/health")
def health_check():
    return {"status": "ok"}
