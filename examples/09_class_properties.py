"""
09 - Class Properties
Properties คือตัวแปรที่อยู่ใน class ใช้เก็บข้อมูลของแต่ละ object
แบ่งเป็น 2 แบบ:
  - Instance property : เฉพาะของแต่ละ object (กำหนดผ่าน self)
  - Class property     : ใช้ร่วมกันทุก object ของ class นั้น
"""


class Person:
    def __init__(self, name, age):
        self.name = name   # instance property
        self.age = age     # instance property


p1 = Person("Emil", 36)
print(p1.name)  # Emil
print(p1.age)   # 36

# แก้ไขค่า property ของ object
p1.age = 40
print(p1.age)  # 40


class Car:
    wheels = 4  # class property (ค่าเดียวกันทุก object ถ้าไม่ override)

    def __init__(self, brand):
        self.brand = brand  # instance property


car1 = Car("Toyota")
car2 = Car("Honda")

print(car1.wheels, car2.wheels)  # 4 4

# เปลี่ยนค่า class property ผ่านชื่อ class จะมีผลกับทุก object
Car.wheels = 6
print(car1.wheels, car2.wheels)  # 6 6

# แต่ถ้ากำหนดผ่าน instance โดยตรง จะสร้าง instance property ใหม่
# ที่บดบัง (override) เฉพาะ object นั้น ไม่กระทบ object อื่น
car1.wheels = 3
print(car1.wheels, car2.wheels)  # 3 6
