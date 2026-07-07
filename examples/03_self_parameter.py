"""
03 - self Parameter
self คือตัวแทนของ object เอง ใช้เข้าถึง attribute/method ภายใน class
(ตั้งชื่ออื่นแทน self ก็ได้ แต่ self คือชื่อที่นิยมใช้ตามธรรมเนียม)
"""


class Person:
    def __init__(mysillyobject, name, age):
        mysillyobject.name = name
        mysillyobject.age = age

    def myfunc(abc):
        print("Hello my name is " + abc.name)


p1 = Person("John", 36)
p1.myfunc()  # Hello my name is John
