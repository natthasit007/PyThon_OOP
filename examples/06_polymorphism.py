"""
06 - Polymorphism (พหุสัณฐาน)
class ต่างกันสามารถมี method ชื่อเดียวกัน แต่ทำงานต่างกันได้
"""


class Car:
    def move(self):
        print("Drive!")


class Boat:
    def move(self):
        print("Sail!")


class Plane:
    def move(self):
        print("Fly!")


for x in (Car(), Boat(), Plane()):
    x.move()

# ผลลัพธ์:
# Drive!
# Sail!
# Fly!
