"""
05 - Inheritance (การสืบทอด)
ให้ child class สืบทอด properties และ methods จาก parent class
"""


class Person:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname

    def printname(self):
        print(self.firstname, self.lastname)


class Student(Person):
    def __init__(self, fname, lname, year):
        super().__init__(fname, lname)  # เรียก __init__ ของ parent
        self.graduationyear = year

    def welcome(self):
        print(
            "Welcome",
            self.firstname,
            self.lastname,
            "to the class of",
            self.graduationyear,
        )


s1 = Student("Mike", "Olsen", 2029)
s1.welcome()
# ผลลัพธ์: Welcome Mike Olsen to the class of 2029
