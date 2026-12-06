from datetime import datetime

class Equipment:
    def __init__(self, name, type, equipment_id, status, condition):
        self.name = name
        self.type = type
        self.equipment_id = equipment_id
        self.status = status
        self.condition = condition
        self.borrower = None
        self.borrow_date = None
        self.return_date = None

    def __str__(self):
        return f"Equipment Name: {self.name}, Type: {self.type}, EQuipment ID: {self.equipment_id}, Status: {self.status}, Condition: {self.condition}"

    def display_info(self):
        print(f"Equipment Name: {self.name}")
        print(f"Type: {self.type}")
        print(f"Equipment ID: {self.equipment_id}")
        print(f"Status: {self.status}")
        print(f"Condition: {self.condition}")

    def borrow_equipment(self, borrower):
        if self.status == "Available" and self.condition == "Good" or self.condition == "Fair":
            self.status = "Borrowed"
            self.borrower = borrower
            self.borrow_date = datetime.now()
            print("Equipment successfully borrowed!")
            return True

        else:
            print("Equipment cannot be borrowed.")
            return False

    def return_equipment(self):
        print("Current status:", self.status)

        if self.status == "Borrowed":
            self.status = "Available"
            self.return_date = datetime.now()
            print("Equipment successfully returned!")

        else:
            print("This equipment was not borrowed.")

    def to_row(self):
        return ["Equipment", self.name, self.type, self.equipment_id, self.status, self.condition]

class Laptop(Equipment):
    def __init__(self, name, type, equipment_id, status, condition, RAM_size, storage_size):
        super().__init__(name, type, equipment_id, status, condition)
        self.RAM_size = RAM_size 
        self.storage_size = storage_size

    def __str__(self):
        return f"{super().__str__()}, RAM: {self.RAM_size}, Storage: {self.storage_size}"

    def display_info(self):
        super().display_info()
        print(f"RAM: {self.RAM_size}")
        print(f"Storage: {self.storage_size}")

    def to_row(self):
            return ["Laptop", self.name, self.type, self.equipment_id, self.status, self.condition, self.RAM_size, self.storage_size]
    

class ArduinoKit(Equipment):
    def __init__(self, name, type, equipment_id, status, condition, board_type):
        super().__init__(name, type, equipment_id, status, condition)
        self.board_type = board_type

    def __str__(self):
        return f"{super().__str__()}, Board Type: {self.board_type}"

    def display_info(self):
        super().display_info()
        print(f"Board Type: {self.board_type}")

    def to_row(self):
            return ["Arduino Kit", self.name, self.type, self.equipment_id, self.status, self.condition, self.board_type]
    

class ScientificCalculator(Equipment):
    def __init__(self, name, type, equipment_id, status, condition, Calculator_model):
        super().__init__(name, type, equipment_id, status, condition)
        self.Calculator_model = Calculator_model

    def __str__(self):
        return f"{super().__str__()}, Calculator Model: {self.Calculator_model}"

    def display_info(self):
        super().display_info()
        print(f"Calculator Model: {self.Calculator_model}")

    def to_row(self):
            return ["Scientific Calculator", self.name, self.type, self.equipment_id, self.status, self.condition, self.Calculator_model]
    
        
class VoiceRecorder(Equipment):
    def __init__(self, name, type, equipment_id, status, condition, Storage_capacity):
        super().__init__(name, type, equipment_id, status, condition)
        self.Storage_capacity = Storage_capacity

    def __str__(self):
        return f"{super().__str__()}, Storage Capacity: {self.Storage_capacity}"

    def display_info(self):
        super().display_info()
        print(f"Storage Capacity: {self.Storage_capacity}")
    def to_row(self):
            return ["Voice Recorder", self.name, self.type, self.equipment_id, self.status, self.condition, self.Storage_capacity]
    

class Tablet(Equipment):
    def __init__(self, name, type, equipment_id, status, condition, storage_capacity, brand):
        super().__init__(name, type, equipment_id, status, condition)
        self.storage_capacity = storage_capacity
        self.brand = brand

    def __str__(self):
        return f"{super().__str__()}, Storage Capacity: {self.storage_capacity}, Brand: {self.brand}"

    def display_info(self):
        super().display_info()
        print(f"Storage Capacity: {self.storage_capacity}")
        print(f"Brand: {self.brand}")

    def to_row(self):
            return ["Tablet", self.name, self.type, self.equipment_id, self.status, self.condition, self.storage_capacity, self.brand]
    

class Webcam(Equipment):
    def __init__(self, name, type, equipment_id, status, condition, resolution):
        super().__init__(name, type, equipment_id, status, condition)
        self.resolution = resolution

    def __str__(self):
        return f"{super().__str__()}, Resolution: {self.resolution}"

    def display_info(self):
        super().display_info()
        print(f"Resolution")

    def to_row(self):
            return ["Webcam", self.name, self.type, self.equipment_id, self.status, self.condition, self.resolution]
    

class PortableProjector(Equipment):
    def __init__(self, name, type, equipment_id, status, condition, lumens, connectivity):
        super().__init__(name, type, equipment_id, status, condition)
        self.lumens = lumens
        self.connectivity = connectivity

    def __str__(self):
        return f"{super().__str__()}, Lumens: {self.lumens}, Connectivity: {self.connectivity}"

    def display_info(self):
        super().display_info()
        print(f"Lumens: {self.lumens}")
        print(f"Connectivity: {self.connectivity}")

    def to_row(self):
            return ["Portable Projector", self.name, self.type, self.equipment_id, self.status, self.condition, self.lumens, self.connectivity]
    

class USBDrive(Equipment):
    def __init__(self, name, type, equipment_id, status, condition, storage_capacity):
        super().__init__(name, type, equipment_id, status, condition)
        self.storage_capacity = storage_capacity

    def __str__(self):
        return f"{super().__str__()}, Storage Capacity: {self.storage_capacity}"

    def display_info(self):
        super().display_info()
        print(f"Storage Capacity: {self.storage_capacity}")

    def to_row(self):
            return ["USB Drive", self.name, self.type, self.equipment_id, self.status, self.condition, self.storage_capacity]
    

class Microphone(Equipment):
    def __init__(self, name, type, equipment_id, status, condition, microphone_type):
        super().__init__(name, type, equipment_id, status, condition)
        self.microphone_type = microphone_type

    def __str__(self):
        return f"{super().__str__()}, Microphone Type: {self.microphone_type}"

    def display_info(self):
        super().display_info()
        print(f"Microphone Type: {self.microphone_type}")

    def to_row(self):
            return ["Microphone", self.name, self.type, self.equipment_id, self.status, self.condition, self.microphone_type]
    

class Mouse(Equipment):
    def __init__(self, name, type, equipment_id, status, condition, connection_type):
        super().__init__(name, type, equipment_id, status, condition)
        self.connection_type = connection_type

    def __str__(self):
        return f"{super().__str__()}, Connection Type: {self.connection_type}"

    def display_info(self):
        super().display_info()
        print(f"Connection Type: {self.connection_type}")

    def to_row(self):
            return ["Mouse", self.name, self.type, self.equipment_id, self.status, self.condition, self.connection_type]
    

class LaptopCharger(Equipment):
    def __init__(self, name, type, equipment_id, status, condition, wattage, brand):
        super().__init__(name, type, equipment_id, status, condition)
        self.wattage = wattage
        self.brand = brand

    def __str__(self):
        return f"{super().__str__()}, Wattage: {self.wattage}, Brand: {self.brand}"

    def display_info(self):
        super().display_info()
        print(f"Wattage: {self.wattage}")
        print(f"Brand: {self.brand}")

    def to_row(self):
            return ["Laptop Charger", self.name, self.type, self.equipment_id, self.status, self.condition, self.wattage, self.brand]
    

