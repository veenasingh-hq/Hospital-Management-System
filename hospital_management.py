# ==========================================
# Day 17: Hospital Management System
# Core Focus: Polymorphism, Search, Discharge & Delete
# ==========================================

class Person:
    """Parent Class representing common details."""
    def __init__(self, name, age, gender, phone):
        self.name = name
        self.age = age
        self.gender = gender
        self.phone = phone

    def display(self):
        """Base display method to be overridden by child classes."""
        return f"Name: {self.name:<12} | Age: {self.age:<3} | Gender: {self.gender:<6} | Phone: {self.phone}"


class Patient(Person):
    """Child Class demonstrating Method Overriding."""
    def __init__(self, name, age, gender, phone, patient_id, disease, status="Admitted"):
        super().__init__(name, age, gender, phone)
        self.patient_id = patient_id
        self.disease = disease
        self.status = status

    # Overriding display() method of Person class
    def display(self):
        base_info = super().display()
        return f"[ID: {self.patient_id:<5}] {base_info} | Disease: {self.disease:<12} | Status: {self.status}"


class Doctor(Person):
    """Child Class demonstrating Method Overriding."""
    def __init__(self, name, age, gender, phone, doctor_id, specialization, experience):
        super().__init__(name, age, gender, phone)
        self.doctor_id = doctor_id
        self.specialization = specialization
        self.experience = experience

    # Overriding display() method of Person class
    def display(self):
        base_info = super().display()
        return f"[ID: {self.doctor_id:<5}] {base_info} | Spec: {self.specialization:<12} | Exp: {self.experience} yrs"


class Hospital:
    """Manager Class with Advanced Features."""
    def __init__(self, name):
        self.hospital_name = name
        self.patients = []
        self.doctors = []

    def add_patient(self):
        print("\n--- 📝 Add New Patient ---")
        patient_id = input("Enter Patient ID (e.g., P101): ").strip()
        name = input("Enter Name: ").strip()
        age = input("Enter Age: ").strip()
        gender = input("Enter Gender: ").strip()
        phone = input("Enter Phone Number: ").strip()
        disease = input("Enter Disease/Issue: ").strip()

        new_patient = Patient(name, age, gender, phone, patient_id, disease)
        self.patients.append(new_patient)
        print(f"✅ Patient '{name}' added successfully!")

    def add_doctor(self):
        print("\n--- 👨‍⚕️ Add New Doctor ---")
        doctor_id = input("Enter Doctor ID (e.g., D201): ").strip()
        name = input("Enter Name: ").strip()
        age = input("Enter Age: ").strip()
        gender = input("Enter Gender: ").strip()
        phone = input("Enter Phone Number: ").strip()
        specialization = input("Enter Specialization: ").strip()
        experience = input("Enter Years of Experience: ").strip()

        new_doctor = Doctor(name, age, gender, phone, doctor_id, specialization, experience)
        self.doctors.append(new_doctor)
        print(f"✅ Doctor '{name}' added successfully!")

    def view_patients(self):
        print("\n--- 🏥 Registered Patients List ---")
        if not self.patients:
            print("No patients found in records.")
            return
        for patient in self.patients:
            # Calls overridden display() method of Patient class
            print(patient.display())

    def view_doctors(self):
        print("\n--- 👨‍⚕️ Registered Doctors List ---")
        if not self.doctors:
            print("No doctors found in records.")
            return
        for doctor in self.doctors:
            # Calls overridden display() method of Doctor class
            print(doctor.display())

    def search_patient(self):
        print("\n--- 🔍 Search Patient by ID ---")
        search_id = input("Enter Patient ID to search: ").strip()
        for patient in self.patients:
            if patient.patient_id == search_id:
                print("\n✅ Patient Found:")
                print(patient.display())
                return
        print(f"❌ No patient found with ID '{search_id}'.")

    def search_doctor(self):
        print("\n--- 🔍 Search Doctor by ID ---")
        search_id = input("Enter Doctor ID to search: ").strip()
        for doctor in self.doctors:
            if doctor.doctor_id == search_id:
                print("\n✅ Doctor Found:")
                print(doctor.display())
                return
        print(f"❌ No doctor found with ID '{search_id}'.")

    def discharge_patient(self):
        print("\n--- 🔄 Discharge Patient ---")
        search_id = input("Enter Patient ID to discharge: ").strip()
        for patient in self.patients:
            if patient.patient_id == search_id:
                if patient.status == "Discharged":
                    print(f"ℹ️ Patient '{patient.name}' is already discharged.")
                else:
                    patient.status = "Discharged"
                    print(f"✅ Patient '{patient.name}' has been successfully discharged!")
                return
        print(f"❌ No patient found with ID '{search_id}'.")

    def delete_doctor(self):
        print("\n--- ❌ Remove Doctor Record ---")
        search_id = input("Enter Doctor ID to remove: ").strip()
        for doctor in self.doctors:
            if doctor.doctor_id == search_id:
                self.doctors.remove(doctor)
                print(f"✅ Doctor '{doctor.name}' removed from records.")
                return
        print(f"❌ No doctor found with ID '{search_id}'.")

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
            print("8. Delete Doctor Record")
            print("9. Exit")
            
            choice = input("\nEnter choice (1-9): ").strip()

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
                self.delete_doctor()
            elif choice == "9":
                print("\nExiting System. Good Bye! 👋")
                break
            else:
                print("❌ Invalid Choice! Please choose between 1 and 9.")


if __name__ == "__main__":
    my_hospital = Hospital("City Care Hospital")
    my_hospital.menu()