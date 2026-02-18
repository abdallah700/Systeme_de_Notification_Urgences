import functools

def log_notification(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Début de la notification...")
        result = func(*args, **kwargs)
        print("Fin de la notification.")
        return result
    return wrapper
