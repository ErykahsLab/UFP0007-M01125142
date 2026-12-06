import csv
from equipment import Equipment, Laptop, ArduinoKit, ScientificCalculator, VoiceRecorder, Tablet, Webcam, PortableProjector, USBDrive, Microphone, Mouse, LaptopCharger

FILENAME = "equipment.csv"


def save_equipment(equipment_list, filename):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)

        for equipment in equipment_list:
            writer.writerow(equipment.to_row())

def make_equipment(row):
    if row[0] == "Equipment":
        return Equipment(row[1], row[2], row[3], row[4], row[5])
    elif row[0] == "Laptop":
        return Laptop(row[1], row[2], row[3], row[4], row[5], row[6], row[7])
    elif row[0] == "Arduino Kit":
        return ArduinoKit(row[1], row[2], row[3], row[4], row[5], row[6])
    elif row[0] == "Scientific Calculator":
        return ScientificCalculator(row[1], row[2], row[3], row[4], row[5], row[6])
    elif row[0] == "Voice Recorder":
        return VoiceRecorder(row[1], row[2], row[3], row[4], row[5], row[6])
    elif row[0] == "Tablet":
        return Tablet(row[1], row[2], row[3], row[4], row[5], row[6], row[7])
    elif row[0] == "Webcam":
        return Webcam(row[1], row[2], row[3], row[4], row[5], row[6])
    elif row[0] == "Portable Projector":
        return PortableProjector(row[1], row[2], row[3], row[4], row[5], row[6], row[7])
    elif row[0] == "USB Drive":
        return USBDrive(row[1], row[2], row[3], row[4], row[5], row[6])
    elif row[0] == "Microphone":
        return Microphone(row[1], row[2], row[3], row[4], row[5], row[6])
    elif row[0] == "Mouse":
        return Mouse(row[1], row[2], row[3], row[4], row[5], row[6])
    elif row[0] == "Laptop Charger":
        return LaptopCharger(row[1], row[2], row[3], row[4], row[5], row[6], row[7])
    else:
        raise ValueError("Unknown equipment type: " + row[0])

def load_equipment(filename):
    equipment_list = []

    try:
        with open(filename, "r", newline="") as f:
            reader = csv.reader(f)

            for row in reader:
                equipment = make_equipment(row)
                equipment_list.append(equipment)

    except FileNotFoundError:
        print("No saved equipment yet.")

    return equipment_list

equipment1 = Laptop("HP Laptop", "Computer", "LAP001", "Available", "Good", "16GB", "512GB")
equipment1.display_info()
#equipment1.borrow_equipment("Ery")
#equipment1.return_equipment()
equipment1.display_info()
equipment2 = Laptop("Lenovo Laptop", "Computer", "LAP002", "Borrowed", "Good", "16GB", "512GB")
equipment2.display_info()
#equipment2.borrow_equipment("Tada")
#equipment2.return_equipment()
equipment2.display_info()
equipment3 = ArduinoKit("Arduino Kit", "Electronics", "ARD001", "Available", "Good", "Arduino Uno")
equipment3.display_info()
#equipment3.borrow_equipment("Zizi")
#equipment3.return_equipment()
equipment3.display_info()
equipment4 = ScientificCalculator("Scientific Calculator", "Calculator", "CALC001", "Unavailable", "Poor", "Casio fx-991ZA")
equipment4.display_info()
#equipment4.borrow_equipment("Neezy")
#equipment4.return_equipment()
equipment4.display_info()
equipment5 = VoiceRecorder("Voice Recorder", "Electronics", "VREC001", "Available", "Good", "8GB")
equipment5.display_info()
#equipment5.borrow_equipment("Sami")
#equipment5.return_equipment()
equipment5.display_info()
equipment6 = Laptop("HP Laptop", "Computer", "LAP003", "Under maintenance", "Poor", "32GB", "512GB")
equipment6.display_info()
#equipment6.borrow_equipment("Tawo")
#equipment6.return_equipment()
equipment6.display_info()
equipment7 = Laptop("HP Laptop", "Computer", "LAP004", "Available", "Good", "64GB", "1TB")
equipment7.display_info()
#equipment7.borrow_equipment("Asante")
#equipment7.return_equipment()
equipment7.display_info()
equipment8 = Laptop("Lenovo Laptop", "Computer", "LAP005", "Available", "Good", "16GB", "512GB")
equipment8.display_info()
#equipment8.borrow_equipment("Jayden")
#equipment8.return_equipment()
equipment8.display_info()
equipment9 = ArduinoKit("Arduino Kit", "Electronics", "ARD002", "Available", "Good", "Arduino Nano")
equipment9.display_info()
#equipment9.borrow_equipment("Wandi")
#equipment9.return_equipment()
equipment9.display_info()
equipment10 = ScientificCalculator("Scientific Calculator", "Calculator", "CALC002", "Available", "Fair", "Casio fx-991EX")
equipment10.display_info()
#equipment10.borrow_equipment("Erykah")
#equipment10.return_equipment()
equipment10.display_info()
equipment11 = Tablet("Samsung Tablet", "Electronics", "TAB001", "Available", "Fair", "128GB", "Samsung")
equipment11.display_info()
#equipment11.borrow_equipment("Maddy")
#equipment11.return_equipment()
equipment11.display_info()
equipment12 = Tablet("Ipad", "Electronics", "TAB002", "Borrowed", "Good", "128GB", "Apple")
equipment12.display_info()
#equipment12.borrow_equipment("Katy")
#equipment12.return_equipment()
equipment12.display_info()
equipment13 = Laptop("Lenovo Laptop", "Computer", "LAP006", "Borrowed", "Fair", "64GB", "1TB")
equipment13.display_info()
#equipment13.borrow_equipment("Noah")
#equipment13.return_equipment()
equipment13.display_info()
equipment14 = ArduinoKit("Arduino Kit", "Electronics", "ARD003", "Under maintenance", "Good", "Arduino Uno")
equipment14.display_info()
#equipment14.borrow_equipment("Racheal")
#equipment14.return_equipment()
equipment14.display_info()
equipment15 = ScientificCalculator("Scientific Calculator", "Calculator", "CALC003", "Borrowed", "Good", "Casio fx-991CW")
equipment15.display_info()
#equipment15.borrow_equipment("Ross")
#equipment15.return_equipment()
equipment15.display_info()
equipment16 = Webcam("Webcam", "Electronics", "WEBC001", "Available", "Good", "1080p")
equipment16.display_info()
#equipment16.borrow_equipment("Chandler")
#equipment16.return_equipment()
equipment16.display_info()
equipment17 = PortableProjector("Portable projector", "Electronics", "PROJ001", "Undermaintenance", "Poor", "3000", "HDMI")
equipment17.display_info()
#equipment17.borrow_equipment("Pheobe")
#equipment17.return_equipment()
equipment17.display_info()
equipment18 = USBDrive("USB drive", "Electronics", "USBD001", "Borrowed", "Fair", "64GB")
equipment18.display_info()
#equipment18.borrow_equipment("Monica")
#equipment18.return_equipment()
equipment18.display_info()
equipment19 = LaptopCharger("Laptop charger", "Electronics", "LPC001", "Available", "Fair", "65W", "HP")
equipment19.display_info()
#equipment19.borrow_equipment("Joey")
#equipment19.return_equipment()
equipment19.display_info()
equipment20 = Microphone("Microphone", "Electronics", "MIC001", "Available", "Good", "Dynamic")
equipment20.display_info()
#equipment20.borrow_equipment("Annabeth")
#equipment20.return_equipment()
equipment20.display_info()
equipment21 = Tablet("Lenovo Tablet", "Electronics", "TAB003", "Available", "Good", "128GB", "Lenovo")
equipment21.display_info()
#equipment21.borrow_equipment("Percy")
#equipment21.return_equipment()
equipment21.display_info()
equipment22 = Laptop("HP Laptop", "Computer", "LAP004", "Borrowed", "Good", "16GB", "512GB")
equipment22.display_info()
#equipment22.borrow_equipment("Grover")
#equipment22.return_equipment()
equipment22.display_info()
equipment23 = ScientificCalculator("Scientific Calculator", "Calculator", "CALC004", "Unavailable", "Poor", "Casio fx-82MS")
equipment23.display_info()
#equipment23.borrow_equipment("Clarrise")
#equipment23.return_equipment()
equipment23.display_info()
equipment24 = VoiceRecorder("Voice Recorder", "Electronics", "VREC001", "Available", "Good", "8GB")
equipment24.display_info()
#equipment24.borrow_equipment("Lola")
#equipment24.return_equipment()
equipment24.display_info()
equipment25 = Laptop("HP Laptop", "Computer", "LAP003", "Undermaintenance", "Poor", "16GB", "512GB")
equipment25.display_info()
#equipment25.borrow_equipment("Lily")
#equipment25.return_equipment()
equipment25.display_info()
equipment26 = Mouse("Mouse", "Electronics", "MOUSE001", "Available", "Fair", "Wireless")
equipment26.display_info()
#equipment26.borrow_equipment("Ezekiel")
#equipment26.return_equipment()
equipment26.display_info()
equipment27 = VoiceRecorder("Voice Recorder", "Electronics", "VREC002", "Available", "Good", "6GB")
equipment27.display_info()
#equipment27.borrow_equipment("Aulani")
#equipment27.return_equipment()
equipment27.display_info()
equipment28 = ArduinoKit("Arduino Kit", "Electronics", "ARD004", "Borrowed", "Good", "Arduino Mega")
equipment28.display_info()
#equipment28.borrow_equipment("Luca")
#equipment28.return_equipment()
equipment28.display_info()
equipment29 = Tablet("Samsung Tablet", "Electronics", "TAB004", "Borrowed", "Good", "128GB", "Samsung")
equipment29.display_info()
#equipment29.borrow_equipment("Matteo")
#equipment29.return_equipment()
equipment29.display_info()
equipment30 = Mouse("Mouse", "Electronics", "MOUSE002", "Available", "Good", "Wire")
equipment30.display_info()
#equipment30.borrow_equipment("Elodea")
#equipment30.return_equipment()
equipment30.display_info()

equipment_list = load_equipment(FILENAME)


borrower_records = {}

print("Number of equipment:", len(equipment_list)) #counts the number of equipment


while True:
    print("Lab Equipment Loans System") #Tthe menu that will continue to run until the user exits
    print("1. View all the equipment")
    print("2. Search for equipment")
    print("3. Borrow equipment")
    print("4. Return equipment")
    print("5. Update equipment")
    print("6. Exit")

    choice = input("Enter your decision: ")

    if choice == "1":
        for equipment in equipment_list:
            print(equipment)

    elif choice =="2":
        equipment_id = input("Enter equipment ID: ")
        for equipment in equipment_list:
            if equipment.equipment_id == equipment_id:
                print(equipment.name)
                print(equipment.equipment_id)
                print(equipment.status)
                break

        else:
            print("Equipment not found.")

    elif choice == "3":
        equipment_id = input("Enter equipment ID of device to be borrowed: ")
        borrower_name = input("Enter name of borrower: ")
        for equipment in equipment_list:
            if equipment.equipment_id == equipment_id:
                success = equipment.borrow_equipment(borrower_name)
                print(equipment.name)
                print(equipment.equipment_id)
                print(equipment.status)
                print(equipment.borrow_date)
                break
                    

        else:
            print("Equipment not found.")

    elif choice == "4":
        equipment_id = input("Enter equipment ID of device to be returned: ")
        for equipment in equipment_list:
            if equipment.equipment_id == equipment_id:
                equipment.return_equipment()
                print(equipment.name)
                print(equipment.equipment_id)
                print(equipment.status)
                print(equipment.return_date)
                break

        else:
            print("Equipment was not borrowed.")

    elif choice == "5":
        equipment_id = input("Enter equipment ID of device to be updated: ")
        for equipment in equipment_list:
            if equipment.equipment_id == equipment_id:
                print(equipment.name)
                print(equipment.status)
                print(equipment.condition)

        while True:
            print("Update options")
            print("1. Change Status")
            print("2. Change condition")
            print("3. Both option 1 and 2")
            print("4. Back to Main Menu")

            choice = input("Enter your decision: ")

            if choice == "1":
                updated_status = input("Enter new status: ")
                equipment.status == updated_status 
                for equipment in equipment_list:
                    print("Equipment successfully updated!")
                    print(f"Updated status:  {updated_status}")
                    print(equipment.name)
                    print(equipment.equipment_id)
                    break

                else:
                    print("Update unsuccessful")
                    break

            elif choice == "2":
                updated_condition = input("Enter new conditon: ")
                equipment.condition == updated_condition 
                for equipment in equipment_list:
                    print("Equipment successfully updated!")
                    print(f"Updated condition:  {updated_condition}")
                    print(equipment.name)
                    print(equipment.equipment_id)
                    break
            
                else:
                    print("Update unsuccessful")
                    break
                    

            elif choice == "3":
                updated_condition = input("Enter new conditon: ")
                equipment.condition = updated_condition
                updated_status = input("Enter new status: ")
                equipment.status = updated_status
                for equipment in equipment_list:             
                    print("Equipment successfully updated!")
                    print(f"Updated condition:  {updated_condition}")
                    print(f"Updated status:  {updated_status}")
                    print(equipment.name)
                    print(equipment.equipment_id)
                    break

                else:
                    print("Update unsuccessful")
                    break

            elif choice == "4":
                 print("Returning to Main Menu")
                 break



    elif choice == "6":
        save_equipment(equipment_list, FILENAME)
        print("Equipment saved:", len(equipment_list))
        print("Thank you for using the LEL System!, See you next time!")
        break #break stops the loop
        
              
        
