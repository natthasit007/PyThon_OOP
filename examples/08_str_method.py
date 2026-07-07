"""
08 - __str__() Method
ค่า default เวลา print(object) จะแสดงชื่อ class + ที่อยู่ใน memory
ซึ่งไม่ค่อยมีประโยชน์ต่อผู้ใช้ เราจึงกำหนด __str__() เพื่อควบคุมว่าตอน
print(object) จะให้แสดงข้อความอะไรแทน
"""


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


p1 = Person("John", 36)
print(p1)  # <__main__.Person object at 0x...> (ไม่มี __str__)


class PersonWithStr:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name}({self.age})"


p2 = PersonWithStr("John", 36)
print(p2)  # John(36)
