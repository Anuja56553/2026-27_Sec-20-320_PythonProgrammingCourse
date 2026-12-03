class Student:
    def __init__(self):
        self.name = input("Enter student name: ")
        self._branch = input("Enter branch: ")
        self.__marks = int(input("Enter marks: "))

    def display(self):
        print("\nStudent Details")
        print("Name:", self.name)
        print("Branch:", self._branch)
        print("Marks:", self.__marks)


s1 = Student()
s1.display()