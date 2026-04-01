from fastapi import FastAPI
from features.auth.router import router as auth_router
from features.devices.router import router as device_router
from features.monitoring.router import router as monitoring_router
from features.events.router import router as events_router
from features.media.router import router as media_router


app = FastAPI(title="Home Security API")

app.include_router(auth_router)
app.include_router(device_router)
app.include_router(monitoring_router)
app.include_router(events_router)
app.include_router(media_router)