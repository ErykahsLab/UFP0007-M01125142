class Equipment:
    def __init__(self, name, type, equipment_id, status, condition):
        self.name = name
        self.type = type
        self.equipment_id = equipment_id
        self.status = status
        self.condition = condition

    def __str__(self):
        return f"Equipment Name: {self.name}, Type: {self.type}, EQuipment ID: {self.equipment_id}, Status: {self.status}, Condition: {self.condition}"


class Laptop(Equipment):
    def __init__(self, name, type, equipment_id, status, condition, RAM_size, storage_size):
        super().__init__(name, type, equipment_id, status, condition)
        self.RAM_size = RAM_size
        self.storage_size = storage_size

    def __str__(self):
        return f"{super().__str__()}, RAM: {self.RAM_size}, Storage: {self.storage_size}"