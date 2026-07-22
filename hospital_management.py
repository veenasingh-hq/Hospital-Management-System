# ==========================================
# Day 21: Hospital Management System
# Core Focus: Inheritance & Basic CRUD
# ==========================================

class Person:
    """Parent Class holding shared attributes for any person in the system."""
    def __init__(self, name, age, gender, phone):
        self.name = name
        self.age = age
        self.gender = gender
        self.phone = phone

    def display_details(self):
        return f"Name: {self.name} | Age: {self.age} | Gender: {self.gender} | Phone: {self.phone}"


class Patient(Person):
    """Child Class inheriting from Person."""
    def __init__(self, name, age, gender, phone, patient_id, disease, status="Admitted"):
        # super() Parent Class (Person) ke __init__ ko call karta hai
        super().__init__(name, age, gender, phone)
        self.patient_id = patient_id
        self.disease = disease
        self.status = status

    def display_patient(self):
        base_info = self.display_details()
        return f"[Patient ID: {self.patient_id}] {base_info} | Disease: {self.disease} | Status: {self.status}"


class Doctor(Person):
    """Child Class inheriting from Person."""
    def __init__(self, name, age, gender, phone, doctor_id, specialization, experience):
        super().__init__(name, age, gender, phone)
        self.doctor_id = doctor_id
        self.specialization = specialization
        self.experience = experience

    def display_doctor(self):
        base_info = self.display_details()
        return f"[Doctor ID: {self.doctor_id}] {base_info} | Specialization: {self.specialization} | Exp: {self.experience} Yrs"


class Hospital:
    """Manager Class to handle system operations."""
    def __init__(self, name):
        self.hospital_name = name
        self.patients = []
        self.doctors = []

    def add_patient(self):
        print("\n--- 📝 Add New Patient ---")
        patient_id = input("Enter Patient ID (e.g., P101): ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        gender = input("Enter Gender: ")
        phone = input("Enter Phone Number: ")
        disease = input("Enter Disease/Issue: ")

        # Object creation using Patient class
        new_patient = Patient(name, age, gender, phone, patient_id, disease)
        self.patients.append(new_patient)
        print(f"✅ Patient '{name}' added successfully!")

    def add_doctor(self):
        print("\n--- 👨‍⚕️ Add New Doctor ---")
        doctor_id = input("Enter Doctor ID (e.g., D201): ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        gender = input("Enter Gender: ")
        phone = input("Enter Phone Number: ")
        specialization = input("Enter Specialization: ")
        experience = input("Enter Years of Experience: ")

        # Object creation using Doctor class
        new_doctor = Doctor(name, age, gender, phone, doctor_id, specialization, experience)
        self.doctors.append(new_doctor)
        print(f"✅ Doctor '{name}' added successfully!")

    def view_patients(self):
        print("\n--- 🏥 Registered Patients ---")
        if not self.patients:
            print("No patients registered yet.")
            return
        
        for idx, patient in enumerate(self.patients, start=1):
            print(f"{idx}. {patient.display_patient()}")

    def view_doctors(self):
        print("\n--- 👨‍⚕️ Registered Doctors ---")
        if not self.doctors:
            print("No doctors registered yet.")
            return

        for idx, doctor in enumerate(self.doctors, start=1):
            print(f"{idx}. {doctor.display_doctor()}")

    def menu(self):
        while True:
            print(f"\n====================================")
            print(f"   🏥 WELCOME TO {self.hospital_name.upper()}   ")
            print(f"====================================")
            print("1. Add Patient")
            print("2. Add Doctor")
            print("3. View All Patients")
            print("4. View All Doctors")
            print("5. Exit")
            
            choice = input("\nEnter choice (1-5): ").strip()

            if choice == "1":
                self.add_patient()
            elif choice == "2":
                self.add_doctor()
            elif choice == "3":
                self.view_patients()
            elif choice == "4":
                self.view_doctors()
            elif choice == "5":
                print("\nExiting System. Good Bye! 👋")
                break
            else:
                print("❌ Invalid Choice! Please enter a number between 1 and 5.")


# Entry point
if __name__ == "__main__":
    app = Hospital("City Care Hospital")
    app.menu()