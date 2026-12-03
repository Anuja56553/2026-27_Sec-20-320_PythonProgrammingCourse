class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog:", input("Enter dog sound: "))

class Cat(Animal):
    def sound(self):
        print("Cat:", input("Enter cat sound: "))


d = Dog()
c = Cat()

d.sound()
c.sound()