class EmergencyMeta(type):
    registry = {}

    def __new__(cls, name, bases, attrs):
        new_class = super().__new__(cls, name, bases, attrs)

        if name != "Emergency":
            EmergencyMeta.registry[name.lower()] = new_class

        return new_class
