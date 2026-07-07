# 🐍 Python OOP Guide

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.x"/>
  <img src="https://img.shields.io/badge/Topic-OOP-4CAF50?style=for-the-badge" alt="OOP"/>
  <img src="https://img.shields.io/badge/Language-Thai%20%2F%20ไทย-FF9800?style=for-the-badge" alt="Thai"/>
</p>

<p align="center">
  คู่มือสอน <b>Object-Oriented Programming (OOP)</b> ในภาษา Python แบบเข้าใจง่าย พร้อมโค้ดตัวอย่างทุกหัวข้อ
  <br>
  อ้างอิงเนื้อหาจาก <a href="https://www.w3schools.com/python/python_oop.asp">W3Schools - Python OOP</a>
</p>

---

## 📚 สารบัญ

| # | หัวข้อ | ไฟล์ตัวอย่าง |
|---|--------|-------------|
| 1 | [Class และ Object](#1-class-และ-object) | [`01_class_object.py`](examples/01_class_object.py) |
| 2 | [`__init__()` Method](#2-init-method) | [`02_init_method.py`](examples/02_init_method.py) |
| 3 | [`self` Parameter](#3-self-parameter) | [`03_self_parameter.py`](examples/03_self_parameter.py) |
| 4 | [Methods](#4-methods) | [`04_methods.py`](examples/04_methods.py) |
| 5 | [Inheritance](#5-inheritance-การสืบทอด) | [`05_inheritance.py`](examples/05_inheritance.py) |
| 6 | [Polymorphism](#6-polymorphism-พหุสัณฐาน) | [`06_polymorphism.py`](examples/06_polymorphism.py) |
| 7 | [Encapsulation](#7-encapsulation-การห่อหุ้มข้อมูล) | [`07_encapsulation.py`](examples/07_encapsulation.py) |
| 8 | [`__str__()` Method](#8-str-method) | [`08_str_method.py`](examples/08_str_method.py) |
| 9 | [Class Properties](#9-class-properties) | [`09_class_properties.py`](examples/09_class_properties.py) |
| 10 | [Class & Static Methods](#10-class--static-methods) | [`10_class_and_static_methods.py`](examples/10_class_and_static_methods.py) |
| 11 | [`pass` Statement](#11-pass-statement) | [`11_pass_statement.py`](examples/11_pass_statement.py) |
| 12 | [Inner Classes](#12-inner-classes-nested-classes) | [`12_inner_classes.py`](examples/12_inner_classes.py) |
| 13 | [getattr/hasattr/setattr/delattr](#13-getattr--hasattr--setattr--delattr) | [`13_attribute_functions.py`](examples/13_attribute_functions.py) |

---

## 🎯 OOP คืออะไร?

Python เป็นภาษาที่รองรับการเขียนโปรแกรมเชิงวัตถุ (Object-Oriented Programming) ช่วยจัดโครงสร้างโค้ดด้วย **class** และ **object** ทำให้:

- ✅ โปรแกรมมีโครงสร้างชัดเจนขึ้น
- ✅ ดูแลรักษาและแก้บั๊กโค้ดได้ง่ายขึ้น
- ✅ เป็นไปตามหลัก **DRY** (Don't Repeat Yourself)
- ✅ นำโค้ดกลับมาใช้ใหม่ได้ด้วยโค้ดที่น้อยลง

> **Class** คือ "พิมพ์เขียว" (blueprint) ที่กำหนดว่า object ควรมีหน้าตาแบบไหน
> **Object** คือสิ่งที่ถูกสร้างขึ้นจาก class นั้น

| Class | Objects |
|-------|---------|
| Fruit | Apple, Banana, Mango |
| Car   | Volvo, Audi, Toyota |

---

## 1. Class และ Object

```python
class Person:
    x = 5

# สร้าง object จาก class Person
p1 = Person()
print(p1.x)  # ผลลัพธ์: 5
```

---

## 2. `__init__()` Method

ทุก class ควรมี method นี้ ซึ่งจะถูกเรียก**อัตโนมัติ**เมื่อสร้าง object ใหม่ ใช้กำหนดค่าเริ่มต้นให้กับ properties

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person("John", 36)
print(p1.name)  # John
print(p1.age)   # 36
```

---

## 3. `self` Parameter

`self` คือตัวแทนของ object นั้นเอง ใช้เข้าถึง attribute และ method ภายใน class เดียวกัน
> 💡 ตั้งชื่อเป็นอย่างอื่นแทน `self` ก็ได้ แต่ `self` เป็นชื่อที่นิยมใช้ตามธรรมเนียม

```python
class Person:
    def __init__(mysillyobject, name, age):
        mysillyobject.name = name
        mysillyobject.age = age

    def myfunc(abc):
        print("Hello my name is " + abc.name)

p1 = Person("John", 36)
p1.myfunc()  # Hello my name is John
```

---

## 4. Methods

ฟังก์ชันที่อยู่ภายใน class เรียกว่า method

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def myfunc(self):
        print("Hello my name is " + self.name)

p1 = Person("John", 36)
p1.myfunc()  # Hello my name is John

p1.age = 40      # แก้ไขค่า property
del p1.age       # ลบ property
del p1           # ลบ object ทั้งหมด
```

---

## 5. Inheritance (การสืบทอด)

ให้ **child class** สืบทอด properties และ methods จาก **parent class**

```python
class Person:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname

    def printname(self):
        print(self.firstname, self.lastname)

class Student(Person):
    def __init__(self, fname, lname, year):
        super().__init__(fname, lname)   # เรียก __init__ ของ parent
        self.graduationyear = year

    def welcome(self):
        print("Welcome", self.firstname, self.lastname,
              "to the class of", self.graduationyear)

s1 = Student("Mike", "Olsen", 2029)
s1.welcome()
# ผลลัพธ์: Welcome Mike Olsen to the class of 2029
```

> 💡 `super()` ทำให้ child class ไม่ต้องเขียนโค้ดของ parent ซ้ำ

---

## 6. Polymorphism (พหุสัณฐาน)

class ต่างกันสามารถมี method **ชื่อเดียวกัน** แต่ทำงาน**ต่างกัน**ได้

```python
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
```

---

## 7. Encapsulation (การห่อหุ้มข้อมูล)

ใช้ underscore บอกระดับการเข้าถึง attribute

| รูปแบบ | ความหมาย |
|--------|-----------|
| `self.name` | public — เข้าถึงได้ตามปกติ |
| `self._age` | protected — ใช้ตามธรรมเนียม (convention) เท่านั้น |
| `self.__salary` | private — Python ทำ name mangling ทำให้เข้าถึงตรงๆ จากภายนอกไม่ได้ |

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self._age = age          # protected
        self.__salary = 50000    # private

    def get_salary(self):
        return self.__salary

p1 = Person("John", 36)
print(p1.get_salary())  # 50000

# print(p1.__salary)  # ❌ AttributeError
```

---

## 8. `__str__()` Method

โดย default เมื่อ `print(object)` ออกมา จะแสดงชื่อ class พร้อมตำแหน่งใน memory ซึ่งไม่มีประโยชน์กับผู้ใช้ทั่วไป การกำหนด `__str__()` ช่วยควบคุมว่าจะแสดงข้อความอะไรแทน

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name}({self.age})"

p1 = Person("John", 36)
print(p1)  # John(36)
```

> ไม่มี `__str__()` จะได้ผลลัพธ์ประมาณ `<__main__.Person object at 0x...>`

---

## 9. Class Properties

Properties แบ่งเป็น 2 แบบ:

| ประเภท | ลักษณะ |
|--------|--------|
| **Instance property** | กำหนดผ่าน `self` แต่ละ object มีค่าของตัวเอง แยกจากกัน |
| **Class property** | กำหนดไว้ที่ตัว class เอง ใช้ร่วมกันทุก object (ถ้าไม่ถูก override) |

```python
class Car:
    wheels = 4  # class property

    def __init__(self, brand):
        self.brand = brand  # instance property

car1 = Car("Toyota")
car2 = Car("Honda")
print(car1.wheels, car2.wheels)  # 4 4

Car.wheels = 6          # เปลี่ยนผ่านชื่อ class -> มีผลกับทุก object
print(car1.wheels, car2.wheels)  # 6 6

car1.wheels = 3         # กำหนดผ่าน instance -> กระทบแค่ object นั้น
print(car1.wheels, car2.wheels)  # 3 6
```

---

## 10. Class & Static Methods

| ประเภท | Decorator | Parameter แรก | ใช้เมื่อไหร่ |
|--------|-----------|----------------|--------------|
| Instance method | (ไม่ต้องมี) | `self` | ทำงานกับข้อมูลของ object นั้นๆ |
| Class method | `@classmethod` | `cls` | ทำงานกับ class โดยรวม เช่น นับจำนวน object |
| Static method | `@staticmethod` | ไม่มี | ฟังก์ชัน utility ที่เกี่ยวกับ class แต่ไม่พึ่งข้อมูล object/class |

```python
class Person:
    population = 0

    def __init__(self, name):
        self.name = name
        Person.population += 1

    def greet(self):
        print(f"Hello, my name is {self.name}")

    @classmethod
    def get_population(cls):
        return cls.population

    @staticmethod
    def is_adult(age):
        return age >= 18

p1 = Person("John")
p2 = Person("Anna")

p1.greet()                      # Hello, my name is John
print(Person.get_population())  # 2
print(Person.is_adult(20))      # True
```

---

## 11. `pass` Statement

class definitions ห้ามเป็นค่าว่างเปล่า ถ้ายังไม่มีเนื้อหาข้างใน (เช่น จะมาเติมทีหลัง) ให้ใช้ `pass` เพื่อไม่ให้เกิด error

```python
class Person:
    pass

p1 = Person()
print(p1)  # ใช้งานได้ปกติ แม้ยังไม่มี property หรือ method ใดๆ
```

---

## 12. Inner Classes (Nested Classes)

Inner class คือ class ที่ถูกประกาศอยู่ **ภายใน** class อื่น เหมาะสำหรับจัดกลุ่ม class ย่อยที่ผูกติดกับ class แม่แน่นแฟ้น และไม่ค่อยถูกใช้แยกเดี่ยวๆ

```python
class Car:
    def __init__(self, brand):
        self.brand = brand
        self.engine = self.Engine()  # สร้าง inner class ตอน init

    def start(self):
        print(f"{self.brand}: ", end="")
        self.engine.ignite()

    class Engine:
        def ignite(self):
            print("Engine started!")

car = Car("Toyota")
car.start()  # Toyota: Engine started!
```

> ต้องสร้าง object ของ outer class ก่อน แล้วจึงเข้าถึง inner class ผ่านมันได้ (`outer.Inner()`)

---

## 13. `getattr` / `hasattr` / `setattr` / `delattr`

ฟังก์ชัน built-in สำหรับจัดการ attribute ของ object แบบ dynamic โดยไม่ต้องเขียน `object.attribute` ตรงๆ มีประโยชน์เมื่อชื่อ attribute เป็นตัวแปรที่กำหนดตอนรันไทม์

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person("John", 36)

getattr(p1, "name")               # "John"
getattr(p1, "email", "N/A")       # "N/A" (ไม่มี attribute นี้ จึงคืนค่า default)

hasattr(p1, "age")                # True
hasattr(p1, "email")              # False

setattr(p1, "email", "john@example.com")  # สร้าง/กำหนด attribute ใหม่
delattr(p1, "email")              # ลบ attribute ออกจาก object
```

---

## 🚀 วิธีรันตัวอย่างโค้ด

```bash
git clone https://github.com/<your-username>/python-oop-guide.git
cd python-oop-guide
python examples/01_class_object.py
```

หรือรันไฟล์อื่นๆ ในโฟลเดอร์ `examples/` ได้ตามลำดับหัวข้อที่สนใจ

---

## 📖 อ้างอิง

- [W3Schools - Python OOP](https://www.w3schools.com/python/python_oop.asp)

## 📄 License

โปรเจกต์นี้เผยแพร่ภายใต้ [MIT License](LICENSE)

---

<p align="center">Made with ❤️ for learning Python OOP</p>
