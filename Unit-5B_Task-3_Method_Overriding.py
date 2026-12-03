class Parent:
    def display(self):
        print("This is Parent class")

class Child(Parent):
    def display(self):
        name = input("Enter student name: ")
        print("Student Name:", name)
        print("This is Child class")


obj = Child()
obj.display()