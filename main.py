from fastapi import FastAPI
from features.auth.router import router as auth_router


app = FastAPI(title="Home Security API")

app.include_router(auth_router)