import time

def add_performance_tracking(cls):
    original_notify = cls.notify

    def new_notify(self, emergency, user_preferences):
        start = time.time()

        result = original_notify(self, emergency, user_preferences)

        end = time.time()
        print(f"Temps d'exécution: {end - start:.4f} secondes")

        return result

    cls.notify = new_notify
    return cls
