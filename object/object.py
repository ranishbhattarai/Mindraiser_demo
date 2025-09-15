class StudentForm:
    def __init__(self, name, age, subjects):
        self.name = name
        self.age = age
        self.subjects = subjects

    def introduction(self):
        print("My name is", self.name, "and I am", self.age, "years old.")
        print("Subjects:", self.subjects)


# 3 objects
s1 = StudentForm("Ramesh", 20, "Math, Science")
s2 = StudentForm("Sita", 19, "English, Nepali")
s3 = StudentForm("Kiran", 21, "Computer, Physics")

s1.introduction()
s2.introduction()
s3.introduction()