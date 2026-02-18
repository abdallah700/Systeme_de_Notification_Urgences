class UserPreferences:
    def __init__(self, sms=True, email=True, push=True, min_priority="LOW"):
        self.sms = sms
        self.email = email
        self.push = push
        self.min_priority = min_priority
