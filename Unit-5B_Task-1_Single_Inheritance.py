class Parent:
    def get_parent(self):
        self.name = input("Enter parent name: ")

class Child(Parent):
    def get_child(self):
        self.child_name = input("Enter child name: ")

    def display(self):
        print("\nFamily Details")
        print("Parent Name:", self.name)
        print("Child Name:", self.child_name)


obj = Child()
obj.get_parent()
obj.get_child()
obj.display()