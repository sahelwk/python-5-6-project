
from abc import ABC, abstractmethod


# Parent Class
class Prescription(ABC):

    def __init__(self, name, patient, age, gender, doctor, date):
        self.name = name
        self.patient = patient
        self.age = age
        self.gender = gender
        self.doctor = doctor
        self.date = date

    def show_basic_info(self):
        print("\n========== PRESCRIPTION ==========")
        print("Prescription Name:", self.name)
        print("Patient:", self.patient)
        print("Age:", self.age)
        print("Gender:", self.gender)
        print("Doctor:", self.doctor)
        print("Date:", self.date)

    @abstractmethod
    def write_prescription(self):
        pass


# Child Class 1: Medicine
class Medicine(Prescription):

    def __init__(self, name, patient, age, gender, doctor, date, medicine_list):
        super().__init__(name, patient, age, gender, doctor, date)
        self.medicine_list = medicine_list

    def write_prescription(self):
        self.show_basic_info()

        print("\n---------- MEDICINE LIST ----------")

        for medicine in self.medicine_list:
            print("Medicine:", medicine[0])
            print("Dosage:", medicine[1])
            print("Frequency:", medicine[2])
            print("Duration:", medicine[3])
            print("---------------------------------")


# Child Class 2: Lab Test
class LabTest(Prescription):

    def __init__(self, name, patient, age, gender, doctor, date, test_list):
        super().__init__(name, patient, age, gender, doctor, date)
        self.test_list = test_list

    def write_prescription(self):
        self.show_basic_info()

        print("\n---------- LAB TEST LIST ----------")

        for test in self.test_list:
            print("Test Name:", test[0])
            print("Description:", test[1])
            print("Purpose:", test[2])
            print("---------------------------------")


# Get common information
print("===== CLINIC PRESCRIPTION SYSTEM =====")

print("\nSelect Prescription Type:")
print("1. Medicine Prescription")
print("2. Lab Test Prescription")

choice = input("\nEnter your choice (1 or 2): ")

name = input("Prescription Name: ")
patient = input("Patient Name: ")
age = input("Patient Age: ")
gender = input("Patient Gender: ")
doctor = input("Doctor Name: ")
date = input("Date: ")


# Medicine Prescription
if choice == "1":

    medicine_list = []

    print("\nEnter Medicines")
    print("Format: Name, Dosage, Frequency, Duration")
    print("Example: Paracetamol, 500mg, 3 times a day, 5 days")
    print("Press Enter without typing to finish.")

    while True:
        medicine = input("\nEnter Medicine: ")

        if medicine == "":
            break
        details = [x.strip() for x in medicine.split(",")]
        if len(details) != 4 or any(not item for item in details):
            print("Invalid input format. Please enter the details in the correct format.")
            continue
        medicine_list.append(details)
        prescription = Medicine(name, patient, age, gender, doctor, date, medicine_list)
        prescription.write_prescription()


# Lab Test Prescription
elif choice == "2":
    test_list = []
    print("\nEnter Lab Tests , name , description , purpose and when you are done press enter without typing anything")


    while True:
        test = input("\nEnter Lab Test: ")

        if test == "":
            break

        test_list.append(test)


        prescription = LabTest(name, patient, age, gender, doctor, date, test_list)

        prescription.write_prescription()


else:
    print("Invalid choice!")
