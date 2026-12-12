class Student:
    def __init__(self):
        self.a = input("Enter the student's name: ")

    def show(self):
        print("This is non-parameterized constructor")
        print("Welcome,", self.a)

s = Student()
s.show()
