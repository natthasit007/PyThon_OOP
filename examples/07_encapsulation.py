"""
07 - Encapsulation (การห่อหุ้มข้อมูล)
ใช้ underscore บอกระดับการเข้าถึง attribute
- _protected  : ใช้ตามธรรมเนียม (convention) ไม่ได้บังคับจริง
- __private   : Python จะทำ name mangling ทำให้เข้าถึงจากภายนอกตรงๆ ไม่ได้
"""


class Person:
    def __init__(self, name, age):
        self.name = name
        self._age = age            # protected
        self.__salary = 50000      # private

    def get_salary(self):
        return self.__salary


p1 = Person("John", 36)
print(p1.get_salary())  # 50000

# print(p1.__salary)  # จะเกิด AttributeError เพราะเข้าถึงตรงๆ ไม่ได้
