# Function ใน Python

Function คือชุดคำสั่งที่เรียกใช้ซ้ำได้ 

```python
def add(a, b):
    return a + b

print(add(2, 3))  # ได้ผลลัพธ์ 5
```

- `def` ใช้สร้าง function
- `a` และ `b` คือข้อมูลที่ส่งเข้าไป
- `return` ใช้ส่งผลลัพธ์กลับ
- `add(2, 3)` คือการเรียกใช้ function

## มี `return` กับไม่มี `return`

มี `return` จะส่งค่ากลับ เพื่อนำไปใช้ต่อได้:

```python
def add(a, b):
    return a + b

total = add(2, 3)  # total เป็น 5
```

ไม่มี `return` ก็ยังทำงานได้ แต่ไม่มีค่าส่งกลับ (ค่าที่ได้คือ `None`):

```python
def show_sum(a, b):
    print(a + b)

result = show_sum(2, 3)  # แสดง 5 แต่ result เป็น None
```

## Recursive function

Recursive คือ function ที่เรียกตัวเอง ต้องมีกรณีหยุด เพื่อไม่ให้เรียกซ้ำไปเรื่อย ๆ

ตัวอย่างหาค่าแฟกทอเรียล เช่น `5! = 5 × 4 × 3 × 2 × 1` (รับจำนวนเต็มตั้งแต่ 0 ขึ้นไป):

```python
def factorial(n):
    if n == 0:          # กรณีหยุด
        return 1
    return n * factorial(n - 1)  # เรียกตัวเองด้วยค่าที่เล็กลง

print(factorial(5))  # ได้ 120
```

`factorial(5)` จะคำนวณ `5 × factorial(4)` ต่อไปจนถึง `factorial(1)` แล้วจึงส่งผลลัพธ์กลับมา

## Class และ OOP อันนี้เนื้อหาเพิ่มเติมเผื่อใครอยากศึกษาเพิ่ม

OOP คือการจัดข้อมูลและ function ที่เกี่ยวข้องไว้ด้วยกัน ซึ่งเดะรายละเอียดจะลงลึกในรายวิชา OOP แต่ในนี้จะอธิบายสั่นๆไว้ก่อน

- **Class** คือแบบพิมพ์เขียวสำหรับสร้างสิ่งของ
- **Object** คือสิ่งที่สร้างจาก class โดย 1 class สร้างได้หลาย Object
- **Attribute** คือข้อมูลของ object ง่ายๆก็คือตัวแปรนั้นแหละ
- **Method** คือ function ที่อยู่ใน class

ตัวอย่าง class สำหรับเก็บข้อมูลนักเรียน:

```python
class Student:
    def __init__(self, name, score):
        self.name = name      # attribute
        self.score = score    # attribute

    def introduce(self):     # method
        print(f"ฉันชื่อ {self.name} ได้คะแนน {self.score}")

student1 = Student("มิน", 90)  # สร้าง object
student1.introduce()             # เรียก method
```

`__init__` ตั้งค่าเริ่มต้นตอนสร้าง object ส่วน `self` หมายถึง object ตัวนั้นเอง เช่น `self.name` คือชื่อของนักเรียนคนนั้น

