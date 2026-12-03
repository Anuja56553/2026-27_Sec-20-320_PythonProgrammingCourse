class Student:
    def get_details(self):
        self.name = input("Enter student name: ")
        self.age = int(input("Enter age: "))
        self.branch = input("Enter branch: ")

    def display(self):
        print("\nStudent Details")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Branch:", self.branch)


s1 = Student()
s1.get_details()
s1.display()