#OOP: Object-Oriented Programming
#object: object is an instance of a class
#class: class is a blueprint for creating objects

class Person:
    name=None
    age=None
    def get_details(self, name, age):
        self.name = name
        self.age = age

    def detail(self):
        print("My name is", self.name, "and I am", self.age, "years old.")

p1 = Person()  #object
p1.get_details("Ramesh", 20)
p1.detail()

p2 = Person()  #object
p2.get_details("Sita", 19)
p2.detail()