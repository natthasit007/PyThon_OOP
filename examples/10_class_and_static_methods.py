"""
10 - Class Methods & Static Methods
- Instance method : method ปกติ รับ self เป็น parameter แรกเสมอ
- Class method     : ใช้ @classmethod รับ cls (ตัว class เอง) แทน self
                      เหมาะกับงานที่เกี่ยวกับ class โดยรวม ไม่ใช่ object เดียว
- Static method    : ใช้ @staticmethod ไม่ต้องรับทั้ง self และ cls
                      เหมาะกับฟังก์ชัน utility ที่เกี่ยวข้องกับ class แต่ไม่ต้อง
                      พึ่งข้อมูลของ object หรือ class เลย
"""


class Person:
    population = 0  # class property ใช้นับจำนวน object ที่สร้างขึ้น

    def __init__(self, name):
        self.name = name
        Person.population += 1

    def greet(self):  # instance method
        print(f"Hello, my name is {self.name}")

    @classmethod
    def get_population(cls):  # class method
        return cls.population

    @staticmethod
    def is_adult(age):  # static method
        return age >= 18


p1 = Person("John")
p2 = Person("Anna")

p1.greet()  # Hello, my name is John
print(Person.get_population())  # 2
print(Person.is_adult(20))      # True
print(Person.is_adult(15))      # False
