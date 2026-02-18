from fastapi import FastAPI
from app.api.routes import router
import app.models
from app.services.notifier import EmergencyNotifier

app = FastAPI(title="UPC Emergency Notification System")

app.include_router(router)

@app.get("/")
def home():
    return {"message": "Bienvenue dans le système de notification UPC"}
print(EmergencyNotifier.__mro__)
