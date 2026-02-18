class PriorityDescriptor:

    VALID_PRIORITIES = ["LOW", "MEDIUM", "HIGH", "URGENT"]

    def __set_name__(self, owner, name):
        self.private_name = "_" + name

    def __get__(self, instance, owner):
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if value not in self.VALID_PRIORITIES:
            raise ValueError(f"Priorité invalide: {value}")
        setattr(instance, self.private_name, value)
