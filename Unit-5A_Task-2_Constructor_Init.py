class Student:
    def __init__(self, name, age, branch):
        self.name = name
        self.age = age
        self.branch = branch

    def display(self):
        print("\nStudent Details")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Branch:", self.branch)


name = input("Enter name: ")
age = int(input("Enter age: "))
branch = input("Enter branch: ")

s1 = Student(name, age, branch)
s1.display()