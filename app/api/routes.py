from fastapi import APIRouter
from app.core.registry import EmergencyMeta
from app.models import emergency
from app.models.channels import SMSChannel, EmailChannel, PushChannel
from app.services import notifier
from app.services.notifier import EmergencyNotifier
from app.models.user import UserPreferences

from app.models.emergency import (
    Urgence_Securitaire,
    Urgence_Meteo,
    Urgence_Sanitaire,
    Urgence_Infrastructure
)

router = APIRouter()


@router.post("/notify/{emergency_type}")
def send_alert(emergency_type: str, description: str):

    emergency_class = EmergencyMeta.registry.get(emergency_type.lower())

    if not emergency_class:
        return {"error": "Type d'urgence inconnu"}

    emergency = emergency_class(description)

    channels = [SMSChannel(), EmailChannel(), PushChannel()]
    notifier = EmergencyNotifier(channels)

    user_preferences = UserPreferences(
        sms=True,
        email=True,
        push=True,
        min_priority="LOW"
    )
   
    notifier.notify(emergency, user_preferences)

    return {
        "status": "Succès",
        "info": f"Alerte envoyée à {emergency_type.upper()}"
    }
