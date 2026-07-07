"""
02 - __init__() Method
method พิเศษที่ถูกเรียกอัตโนมัติเมื่อสร้าง object ใหม่
ใช้กำหนดค่าเริ่มต้นให้กับ properties ของ object
"""


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


p1 = Person("John", 36)
print(p1.name)  # John
print(p1.age)   # 36
