class Parent:
    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name

class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

    def get_age(self):
        return self.age

class Grandchild(Child):
    def __init__(self, name, age, location):
        super().__init__(name, age)
        self.location = location

    def get_location(self):
        return self.location

name = input("Enter Name: ")
age = int(input("Enter Age: "))
location = input("Enter Location: ")

person = Grandchild(name, age, location)

print("\n--- Person Details ---")
print("Name:", person.get_name())
print("Age:", person.get_age())
print("Location:", person.get_location())
