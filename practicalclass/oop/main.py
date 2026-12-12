# prescription
# first we create parent class for prescription and we add some generale inforamtion (name , age ,patient,doctor ,date )
# then we want create two type of priscriptions  medicines and other one is lattest
# then in user we want to choose one type of priscrtion 1 for medicine and 2 for labtest
from abc import ABC, abstractmethod


class Prescription(ABC):
    def __init__(self, name, age, patient, doctor, date):
        self.name = name
        self.age = age
        self.patient = patient
        self.doctor = doctor
        self.date = date

    def display_info(self):
        print(f"Name : {self.name}")
        print(f"age : {self.age}")
        print(f"patient : {self.patient}")
        print(f"doctor : {self.doctor}")
        print(f"date : {self.date}")

    @abstractmethod
    def write_priscription(self):
        pass


class Medicine(Prescription):
    def __init__(self, name, age, patient, doctor, date, medicine_list):
        super().__init__(name, age, patient, doctor, date)
        self.medicine_list = medicine_list

    def write_priscription(self):
        self.display_info()
        print("---------------------------")
        for medicine in self.medicine_list:
            print(f"Medicine Name: {medicine[0]}")
            print(f"Dosage: {medicine[1]}")


class Lattest(Prescription):
    def __init__(self, name, age, patient, doctor, date, lattest_list):
        super().__init__(name, age, patient, doctor, date)
        self.lattest_list = lattest_list

    def write_priscription(self):
        self.display_info()
        print("----------------------")
        for lattest in self.lattest_list:
            print(f"Lattest Name: {lattest[0]}")
            print(f"Result: {lattest[1]}")


print("========== Welcome to the Prescription System ========")
print("Please choose the type of prescription:")
print("1. Medicine")
print("2. Lattest")
choice = input("Enter your choice (1 or 2): ")
if choice == "1":
    name = input("Enter your name: ")
    age = input("Enter your age: ")
    patient = input("Enter patient name: ")
    doctor = input("Enter doctor name: ")
    date = input("Enter date (YYYY-MM-DD): ")
    medicine_list = []
    print("Example : panadol , 1+1+1: ")
    while True:
        medicine_name = input(
            "Enter medicine name and dosage separated by a comma (or press Enter to finish): "
        )
        if medicine_name == "":
            break
        details = [item.strip() for item in medicine_name.split(",")]
        if len(details) != 2 or any(not item for item in details):
            print(
                "Invalid input. Please enter medicine name and dosage separated by a comma."
            )
            continue
        medicine_list.append(details)
    prescription = Medicine(name, age, patient, doctor, date, medicine_list)
    prescription.write_priscription()
