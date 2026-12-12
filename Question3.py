class Details:
    def get_details(self):
        self.name = input("Enter Name: ")
        self.age = int(input("Enter Age: "))

class Employee(Details):
    def get_employee_details(self):
        self.get_details()
        self.employee_id = input("Enter Employee ID: ")
        self.department = input("Enter Department: ")

    def display_employee(self):
        print("\n--- Employee Details ---")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.employee_id)
        print("Department:", self.department)

class Patient(Details):
    def get_patient_details(self):
        self.get_details()
        self.patient_id = input("Enter Patient ID: ")
        self.disease = input("Enter Disease: ")

    def display_patient(self):
        print("\n--- Patient Details ---")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Patient ID:", self.patient_id)
        print("Disease:", self.disease)

emp = Employee()
emp.get_employee_details()

pat = Patient()
pat.get_patient_details()

emp.display_employee()
pat.display_patient()
