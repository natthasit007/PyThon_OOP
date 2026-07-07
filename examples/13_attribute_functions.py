"""
13 - getattr / hasattr / setattr / delattr
ฟังก์ชัน built-in สำหรับจัดการ attribute ของ object แบบ dynamic
โดยไม่ต้องเขียน object.attribute ตรงๆ (มีประโยชน์เมื่อชื่อ attribute
เป็นตัวแปรที่กำหนดตอนรันไทม์)
"""


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


p1 = Person("John", 36)

# getattr(object, ชื่อ attribute, [ค่า default])
print(getattr(p1, "name"))          # John
print(getattr(p1, "email", "N/A"))  # N/A (ไม่มี attribute นี้ จึงคืนค่า default)

# hasattr(object, ชื่อ attribute) -> True/False
print(hasattr(p1, "age"))    # True
print(hasattr(p1, "email"))  # False

# setattr(object, ชื่อ attribute, ค่า) -> กำหนดหรือสร้าง attribute ใหม่
setattr(p1, "email", "john@example.com")
print(p1.email)  # john@example.com

# delattr(object, ชื่อ attribute) -> ลบ attribute ออกจาก object
delattr(p1, "email")
print(hasattr(p1, "email"))  # False
