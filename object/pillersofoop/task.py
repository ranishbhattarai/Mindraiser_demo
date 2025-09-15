# create class Animal, attributes like eye, ear, tail, legs,...., methods like eat, sound,....
# create class Cat, it should inherit animal class defined new attribute which is not included in Animal class, and override a method
# create 3 objects of child class of child class
class Animal:
    def __init__(self, eye, ear, tail, legs):
        self.eye = eye
        self.ear = ear
        self.tail = tail
        self.legs = legs

    def eat(self):
        print("Animal is eating")

    def sound(self):
        print("Animal makes a sound")

class Cat(Animal):
    def __init__(self, eye, ear, tail, legs, color):
        super().__init__(eye, ear, tail, legs)
        self.color = color

    def sound(self):
        print("Cat meows")

cat1 = Cat(2, 2, 1, 4, "black")
cat2 = Cat(2, 2, 1, 4, "white")
cat3 = Cat(2, 2, 1, 4, "orange")
cat1.eat()
cat1.sound()
print(f"Cat1 color: {cat1.color}")
print(f"Cat2 color: {cat2.color}")
print(f"Cat3 color: {cat3.color}")
