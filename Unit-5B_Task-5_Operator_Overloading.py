class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)

    def display(self):
        print("Sum:", self.value)


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

n1 = Number(num1)
n2 = Number(num2)

result = n1 + n2

result.display()