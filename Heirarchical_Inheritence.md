# Hierarchical Inheritance in Python

This Python project demonstrates **Hierarchical Inheritance** using a base class `Details` and two derived classes `Employee` and `Patient`. The program collects and displays details for both employees and patients.

## 🎯 Aim

To write a Python program that uses **Hierarchical Inheritance** to input and display **Employee** and **Patient** details.

## 📘 Description

- **Base Class:** `Details`
  - Stores common attributes: `name`, `age`
  - Provides methods: `getName()`, `getAge()`

- **Derived Class 1:** `Employee`
  - Inherits from `Details`
  - Adds: `employee_id`, `department`
  - Method: `getEmployeeDetails()`

- **Derived Class 2:** `Patient`
  - Inherits from `Details`
  - Adds: `patient_id`, `disease`
  - Method: `getPatientDetails()`

## 🧠 Algorithm

1. Create base class `Details` with common attributes.
2. Create `Employee` class extending `Details`, adding employee-specific data.
3. Create `Patient` class extending `Details`, adding patient-specific data.
4. Get user input for employee and patient data.
5. Display collected information using class methods.

## Program
```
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
```
## Sample Output
```
Enter Name: Alice
Enter Age: 30
Enter Employee ID: E102
Enter Department: HR
Enter Name: Bob
Enter Age: 45
Enter Patient ID: P501
Enter Disease: Fever

--- Employee Details ---
Name: Alice
Age: 30
Employee ID: E102
Department: HR

--- Patient Details ---
Name: Bob
Age: 45
Patient ID: P501
Disease: Fever
```

