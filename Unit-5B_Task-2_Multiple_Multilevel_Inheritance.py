# Multiple Inheritance
class Father:
    def get_father(self):
        self.father = input("Enter father name: ")

class Mother:
    def get_mother(self):
        self.mother = input("Enter mother name: ")

class Child(Father, Mother):
    def get_child(self):
        self.child = input("Enter child name: ")

    def display(self):
        print("\nMultiple Inheritance")
        print("Father:", self.father)
        print("Mother:", self.mother)
        print("Child:", self.child)


obj = Child()
obj.get_father()
obj.get_mother()
obj.get_child()
obj.display()


# Multilevel Inheritance
class Grandparent:
    def get_grandparent(self):
        self.grandparent = input("\nEnter grandparent name: ")

class Parent(Grandparent):
    def get_parent(self):
        self.parent = input("Enter parent name: ")

class Student(Parent):
    def get_student(self):
        self.student = input("Enter student name: ")

    def display(self):
        print("\nMultilevel Inheritance")
        print("Grandparent:", self.grandparent)
        print("Parent:", self.parent)
        print("Student:", self.student)


s1 = Student()
s1.get_grandparent()
s1.get_parent()
s1.get_student()
s1.display()