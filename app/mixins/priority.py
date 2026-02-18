class HighPriorityMixin:
    priority_level = "URGENT"

    def escalate(self):
        print("Escalade immédiate activée.")
