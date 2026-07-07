"""
12 - Inner Classes (Nested Classes)
Inner class คือ class ที่ถูกประกาศอยู่ภายใน class อื่น เหมาะสำหรับจัดกลุ่ม
class ย่อยที่เกี่ยวข้องกันแน่นแฟ้นกับ class แม่ และไม่ค่อยถูกใช้แยกเดี่ยวๆ
"""


class Outer:
    def __init__(self):
        self.name = "Outer Class"

    class Inner:
        def __init__(self):
            self.name = "Inner Class"

        def display(self):
            print("This is the inner class")


outer = Outer()
print(outer.name)  # Outer Class

# ต้องสร้าง object ของ outer ก่อน แล้วค่อยสร้าง object ของ inner ผ่านมัน
inner = outer.Inner()
inner.display()  # This is the inner class
print(inner.name)  # Inner Class


# ตัวอย่างใช้งานจริง: Car ที่มี Engine เป็นส่วนประกอบภายใน
class Car:
    def __init__(self, brand):
        self.brand = brand
        self.engine = self.Engine()  # สร้าง inner class ตอน init เลย

    def start(self):
        print(f"{self.brand}: ", end="")
        self.engine.ignite()

    class Engine:
        def ignite(self):
            print("Engine started!")


car = Car("Toyota")
car.start()  # Toyota: Engine started!
