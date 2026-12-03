import types
import sys

# Creating a custom package
mypackage = types.ModuleType("mypackage")
mypackage.__path__ = []
sys.modules["mypackage"] = mypackage

# Creating first module
addition = types.ModuleType("mypackage.addition")

def add(a, b):
    return a + b

addition.add = add
sys.modules["mypackage.addition"] = addition

# Creating second module
subtraction = types.ModuleType("mypackage.subtraction")

def subtract(a, b):
    return a - b

subtraction.subtract = subtract
sys.modules["mypackage.subtraction"] = subtraction

# Importing modules
from mypackage.addition import add
from mypackage.subtraction import subtract

# User input
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", add(a, b))
print("Subtraction:", subtract(a, b))