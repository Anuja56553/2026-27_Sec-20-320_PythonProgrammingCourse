class Student:
    college = "NRI University"

    def instance_method(self):
        self.name = input("Enter student name: ")
        print("Student Name:", self.name)

    @classmethod
    def class_method(cls):
        print("College Name:", cls.college)

    @staticmethod
    def static_method():
        print("Welcome to Python Programming")


s1 = Student()

s1.instance_method()
Student.class_method()
Student.static_method()