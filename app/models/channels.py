from abc import ABC, abstractmethod


class NotificationChannel(ABC):

    @abstractmethod
    def send(self, message: str):
        pass

class SMSChannel(NotificationChannel):
    def send(self, message: str):
        raise Exception("Erreur SMS")



class EmailChannel(NotificationChannel):
    def send(self, message: str):
        print(f"[EMAIL] {message}")


class PushChannel(NotificationChannel):
    def send(self, message: str):
        print(f"[PUSH] {message}")
