from app.mixins.confirmation import ConfirmationMixin
from app.mixins.priority import HighPriorityMixin
from app.mixins.logging import log_notification
from app.models.channels import EmailChannel, EmailChannel, PushChannel, PushChannel, SMSChannel

from app.core.class_decorators import add_performance_tracking

@add_performance_tracking
class EmergencyNotifier(ConfirmationMixin, HighPriorityMixin):

    def __init__(self, channels):
        self.channels = channels

    @log_notification
    def notify(self, emergency, user_preferences):
        print("DEBUG : notify() exécuté")

        PRIORITY_ORDER = {
            "LOW": 1,
            "MEDIUM": 2,
            "HIGH": 3,
            "URGENT": 4
        }


        if PRIORITY_ORDER[emergency.priority] < PRIORITY_ORDER[user_preferences.min_priority]:
            print("Priorité insuffisante pour cet utilisateur.")
            return

        message = emergency.get_message()

        for channel in self.channels:
            if isinstance(channel, SMSChannel) and not user_preferences.sms:
                continue
            if isinstance(channel, EmailChannel) and not user_preferences.email:
                continue
            if isinstance(channel, PushChannel) and not user_preferences.push:
                continue

            try:
                channel.send(message)
            except Exception:
                print(f"Erreur avec {channel.__class__.__name__}, fallback...")

        if emergency.priority == "URGENT":
            self.escalate()

        self.confirm_delivery()
