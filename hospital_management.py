# ==========================================
# Day 18: Hospital Management System (Final)
# Features: Encapsulation, JSON Persistence, Validation, Analytics
# ==========================================

import json
import os


class Person:
    """Parent Class representing common details with Encapsulation."""
    def __init__(self, name, age, gender, phone):
        self._name = name          # Protected attributes using single underscore
        self._age = age
        self._gender = gender
        self._phone = phone

    def display(self):
        """Base display method to be overridden by child classes."""
        return f"Name: {self._name:<12} | Age: {self._age:<3} | Gender: {self._gender:<6} | Phone: {self._phone}"


class Patient(Person):
    """Child Class demonstrating Encapsulation and Method Overriding."""
    def __init__(self, name, age, gender, phone, patient_id, disease, status="Admitted"):
        super().__init__(name, age, gender, phone)
        self._patient_id = patient_id
        self._disease = disease
        self._status = status

    # Getters and Setters for Encapsulation
    def get_id(self):
        return self._patient_id

    def get_status(self):
        return self._status

    def set_status(self, new_status):
        self._status = new_status

    def to_dict(self):
        """Convert object to dictionary for JSON persistence."""
        return {
            "name": self._name,
            "age": self._age,
            "gender": self._gender,
            "phone": self._phone,
            "patient_id": self._patient_id,
            "disease": self._disease,
            "status": self._status
        }

    # Overriding display() method
    def display(self):
        base_info = super().display()
        return f"[ID: {self._patient_id:<5}] {base_info} | Disease: {self._disease:<12} | Status: {self._status}"


class Doctor(Person):
    """Child Class demonstrating Encapsulation and Method Overriding."""
    def __init__(self, name, age, gender, phone, doctor_id, specialization, experience):
        super().__init__(name, age, gender, phone)
        self._doctor_id = doctor_id
        self._specialization = specialization
        self._experience = experience

    # Getters
    def get_id(self):
        return self._doctor_id

    def to_dict(self):
        """Convert object to dictionary for JSON persistence."""
        return {
            "name": self._name,
            "age": self._age,
            "gender": self._gender,
            "phone": self._phone,
            "doctor_id": self._doctor_id,
            "specialization": self._specialization,
            "experience": self._experience
        }

    # Overriding display() method
    def display(self):
        base_info = super().display()
        return f"[ID: {self._doctor_id:<5}] {base_info} | Spec: {self._specialization:<12} | Exp: {self._experience} yrs"


class Hospital:
    """Manager Class with Data Persistence, Validation & Analytics."""
    DB_FILE = "hospital_data.json"

    def __init__(self, name):
        self.hospital_name = name
        self.patients = []
        self.doctors = []
        self.load_data()  # Load saved records automatically on startup

    def save_data(self):
        """Save patients and doctors to JSON file."""
        data = {
            "patients": [p.to_dict() for p in self.patients],
            "doctors": [d.to_dict() for d in self.doctors]
        }
        try:
            with open(self.DB_FILE, "w") as f:
                json.dump(data, f, indent=4)
        except Exception as e:
            print(f"❌ Error saving data: {e}")

    def load_data(self):
        """Load patients and doctors from JSON file."""
        if not os.path.exists(self.DB_FILE):
            return

        try:
            with open(self.DB_FILE, "r") as f:
                data = json.load(f)
                for p in data.get("patients", []):
                    self.patients.append(Patient(p["name"], p["age"], p["gender"], p["phone"], p["patient_id"], p["disease"], p["status"]))
                for d in data.get("doctors", []):
                    self.doctors.append(Doctor(d["name"], d["age"], d["gender"], d["phone"], d["doctor_id"], d["specialization"], d["experience"]))
        except Exception as e:
            print(f"⚠️ Warning: Could not load existing data ({e})")

    # Helper for integer validation (prevents crashes)
    def _get_valid_int(self, prompt):
        while True:
            try:
                val = int(input(prompt).strip())
                if val <= 0:
                    print("❌ Please enter a positive number.")
                    continue
                return val
            except ValueError:
                print("❌ Invalid input! Please enter numbers only.")

    def add_patient(self):
        print("\n--- 📝 Add New Patient ---")
        patient_id = input("Enter Patient ID (e.g., P101): ").strip()
        
        # Check duplicate ID
        if any(p.get_id() == patient_id for p in self.patients):
            print(f"❌ Error: Patient ID '{patient_id}' already exists!")
            return

        name = input("Enter Name: ").strip()
        age = self._get_valid_int("Enter Age: ")
        gender = input("Enter Gender: ").strip()
        phone = input("Enter Phone Number: ").strip()
        disease = input("Enter Disease/Issue: ").strip()

        new_patient = Patient(name, age, gender, phone, patient_id, disease)
        self.patients.append(new_patient)
        self.save_data()
        print(f"✅ Patient '{name}' added and saved successfully!")

    def add_doctor(self):
        print("\n--- 👨‍⚕️ Add New Doctor ---")
        doctor_id = input("Enter Doctor ID (e.g., D201): ").strip()

        if any(d.get_id() == doctor_id for d in self.doctors):
            print(f"❌ Error: Doctor ID '{doctor_id}' already exists!")
            return

        name = input("Enter Name: ").strip()
        age = self._get_valid_int("Enter Age: ")
        gender = input("Enter Gender: ").strip()
        phone = input("Enter Phone Number: ").strip()
        specialization = input("Enter Specialization: ").strip()
        experience = self._get_valid_int("Enter Years of Experience: ")

        new_doctor = Doctor(name, age, gender, phone, doctor_id, specialization, experience)
        self.doctors.append(new_doctor)
        self.save_data()
        print(f"✅ Doctor '{name}' added and saved successfully!")

    def view_patients(self):
        print("\n--- 🏥 Registered Patients List ---")
        if not self.patients:
            print("No patients found in records.")
            return
        for patient in self.patients:
            print(patient.display())

    def view_doctors(self):
        print("\n--- 👨‍⚕️ Registered Doctors List ---")
        if not self.doctors:
            print("No doctors found in records.")
            return
        for doctor in self.doctors:
            print(doctor.display())

    def search_patient(self):
        print("\n--- 🔍 Search Patient by ID ---")
        search_id = input("Enter Patient ID: ").strip()
        for patient in self.patients:
            if patient.get_id() == search_id:
                print("\n✅ Patient Found:")
                print(patient.display())
                return
        print(f"❌ No patient found with ID '{search_id}'.")

    def search_doctor(self):
        print("\n--- 🔍 Search Doctor by ID ---")
        search_id = input("Enter Doctor ID: ").strip()
        for doctor in self.doctors:
            if doctor.get_id() == search_id:
                print("\n✅ Doctor Found:")
                print(doctor.display())
                return
        print(f"❌ No doctor found with ID '{search_id}'.")

    def discharge_patient(self):
        print("\n--- 🔄 Discharge Patient ---")
        search_id = input("Enter Patient ID to discharge: ").strip()
        for patient in self.patients:
            if patient.get_id() == search_id:
                if patient.get_status() == "Discharged":
                    print("ℹ️ Patient is already discharged.")
                else:
                    patient.set_status("Discharged")
                    self.save_data()
                    print("✅ Patient has been successfully discharged and records updated!")
                return
        print(f"❌ No patient found with ID '{search_id}'.")

    def delete_patient(self):
        print("\n--- 🗑️ Delete Patient Record ---")
        search_id = input("Enter Patient ID to delete: ").strip()
        for patient in self.patients:
            if patient.get_id() == search_id:
                self.patients.remove(patient)
                self.save_data()
                print("✅ Patient record deleted successfully!")
                return
        print(f"❌ No patient found with ID '{search_id}'.")

    def generate_report(self):
        """Display analytical summary of hospital metrics."""
        print(f"\n==========================================")
        print(f"   📊 {self.hospital_name.upper()} - SUMMARY REPORT   ")
        print(f"==========================================")
        total_patients = len(self.patients)
        admitted = sum(1 for p in self.patients if p.get_status() == "Admitted")
        discharged = sum(1 for p in self.patients if p.get_status() == "Discharged")
        total_doctors = len(self.doctors)

        print(f"👨‍⚕️ Total Doctors On Board : {total_doctors}")
        print(f"🏥 Total Patients Handled   : {total_patients}")
        print(f"  ├─ 🛌 Currently Admitted  : {admitted}")
        print(f"  └─ 🟢 Total Discharged     : {discharged}")
        print("==========================================")

    def menu(self):
        while True:
            print(f"\n==========================================")
            print(f"   🏥 WELCOME TO {self.hospital_name.upper()}   ")
            print(f"==========================================")
            print("1. Add Patient")
            print("2. Add Doctor")
            print("3. View All Patients")
            print("4. View All Doctors")
            print("5. Search Patient by ID")
            print("6. Search Doctor by ID")
            print("7. Discharge Patient")
            print("8. Delete Patient Record")
            print("9. Hospital Summary Report")
            print("10. Exit")
            
            choice = input("\nEnter choice (1-10): ").strip()

            if choice == "1":
                self.add_patient()
            elif choice == "2":
                self.add_doctor()
            elif choice == "3":
                self.view_patients()
            elif choice == "4":
                self.view_doctors()
            elif choice == "5":
                self.search_patient()
            elif choice == "6":
                self.search_doctor()
            elif choice == "7":
                self.discharge_patient()
            elif choice == "8":
                self.delete_patient()
            elif choice == "9":
                self.generate_report()
            elif choice == "10":
                print("\nExiting System. Data saved. Good Bye! 👋")
                break
            else:
                print("❌ Invalid Choice! Please enter a number between 1 and 10.")


if __name__ == "__main__":
    my_hospital = Hospital("City Care Hospital")
    my_hospital.menu()