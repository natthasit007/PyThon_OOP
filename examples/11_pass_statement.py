"""
11 - pass Statement
class definitions ห้ามเป็นค่าว่างเปล่า ถ้าจำเป็นต้องเขียน class ที่ยังไม่มี
เนื้อหาข้างใน (เช่น จะมาเติมทีหลัง) ให้ใช้ pass เพื่อไม่ให้เกิด error
"""


class Person:
    pass


# ใช้ได้ตามปกติ แม้ยังไม่มี property หรือ method ใดๆ
p1 = Person()
print(p1)  # <__main__.Person object at 0x...>


# ใช้ pass ใน method ที่ยังไม่ implement ก็ได้เช่นกัน
class Animal:
    def make_sound(self):
        pass  # ยังไม่กำหนดพฤติกรรม รอ subclass มาเขียนทับ (override)


a1 = Animal()
a1.make_sound()  # ไม่มีอะไรเกิดขึ้น แต่ไม่ error
