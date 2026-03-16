class OfficeEquipment:
    
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def display_info(self):
        print(f"Общее устройство: {self.brand} {self.model}, цена: {self.price}")

class Printer(OfficeEquipment):
    
    def __init__(self, brand, model, price, paper_type):
        super().__init__(brand, model, price)
        self.paper_type = paper_type

    def print_document(self):
        print(f"Печать документа на {self.brand} {self.model} c бумагой {self.paper_type}")

class Scanner(OfficeEquipment):
    
    def __init__(self, brand, model, price, resolution):
        super().__init__(brand, model, price)
        self.resolution = resolution

    def scan_document(self):
        print(f"Сканирование документа на {self.brand} {self.model} с разрешением {self.resolution} dpi")

my_printer = Printer("HP", "LaserJet 1018", 15000, "A4")
my_scanner = Scanner("Canon", "LiDE 400", 8000, 2400)

print("--- Тестирование Принтера ---")
my_printer.display_info()      
my_printer.print_document()    

print("\n--- Тестирование Сканера ---")
my_scanner.display_info()      
my_scanner.scan_document()     