
from app.core.registry import EmergencyMeta
from app.core.descriptors import PriorityDescriptor

class Emergency(metaclass=EmergencyMeta):
    priority = PriorityDescriptor()

    def __init__(self, title: str, description: str, priority: str):
        self.title = title
        self.description = description
        self.priority = priority

    def get_message(self):
        return f"[{self.priority}] {self.title} : {self.description}"


class Urgence_Securitaire(Emergency):
    def __init__(self, description):
        super().__init__("Alerte Sécurité", description, "URGENT")


class Urgence_Meteo(Emergency):
    def __init__(self, description):
        super().__init__("Alerte Météo", description, "HIGH")


class Urgence_Sanitaire(Emergency):
    def __init__(self, description):
        super().__init__("Alerte Sanitaire", description, "HIGH")


class Urgence_Infrastructure(Emergency):
    def __init__(self, description):
        super().__init__("Problème Infrastructure", description, "MEDIUM")
