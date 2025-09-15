#polymorphism: the ability to take many forms
#morph: shape
# same method name, different behaviors based on the 
# object that calls the method
# a=10
# b=5
# x="hello"
# y="Hi"
# sum = a.__add__(b) #15
# print(sum)

# add = x.__add__(y) #helloHi
# print(add)

class Dog:
    def speak(self):
        print("Woof!")

class Cat:
    def speak(self):
        print("Meow!")


di = Dog()
ci = Cat()

di.speak() #Woof!
ci.speak() #Meow!