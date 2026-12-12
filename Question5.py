class Calculation1:
    def Summation(self, a, b):
        return a + b

class Calculation2:
    def Subtraction(self, a, b):
        return a - b

class Derived(Calculation1, Calculation2):
    def Division(self, a, b):
        if b == 0:
            return "Division by zero is not allowed"
        return a / b

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

obj = Derived()

print("\n--- Results ---")
print("Summation:", obj.Summation(num1, num2))
print("Subtraction:", obj.Subtraction(num1, num2))
print("Division:", obj.Division(num1, num2))
