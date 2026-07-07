"""
04 - Methods
ฟังก์ชันที่อยู่ภายใน class เรียกว่า method
"""


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def myfunc(self):
        print("Hello my name is " + self.name)


p1 = Person("John", 36)
p1.myfunc()  # Hello my name is John

# แก้ไขค่า property
p1.age = 40
print(p1.age)  # 40

# ลบ property
del p1.age

# ลบ object ทั้งหมด
del p1
