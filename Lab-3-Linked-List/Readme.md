# Lab 3: Singly Linked List

## Linked List คืออะไร?

Linked List คือข้อมูลหลายชิ้นที่เชื่อมต่อกันเป็นลำดับ แต่ละชิ้นเรียกว่า **Node** และมี 2 ส่วน:

- `data` เก็บข้อมูล
- `next` ชี้ไปยัง Node ถัดไป

ตัวอย่าง:

```text
head
 ↓
[10 | next] → [20 | next] → [30 | None]
```

`head` เก็บตำแหน่งของ Node แรก ส่วน `None` หมายถึงไม่มี Node ถัดไปแล้ว

## `.data` และ `.next` ใน Python คืออะไร?

ใน Python เครื่องหมายจุด `.` ใช้เข้าถึงข้อมูลหรือการทำงานที่อยู่ใน object ดังนั้น `.data` และ `.next` คือข้อมูลประจำ Node แต่ละตัว:

- `node.data` คือค่าที่ Node เก็บไว้ เช่น `10`
- `node.next` คือการอ้างถึง Node ถัดไป ถ้าเป็น Node สุดท้ายจะเป็น `None`

ตัวอย่างการเชื่อม Node สองตัว:

```python
first = Node(10)
second = Node(20)
first.next = second

print(first.data)       # 10: ค่าที่เก็บใน Node แรก
print(first.next.data)  # 20: ไป Node ถัดไป แล้วอ่านค่าของมัน
```

ภาพของข้อมูลหลังเชื่อมกัน:

```text
first.data                first.next.data
    10  ── first.next ──→      20  ──→ None
```

เวลาเดินดู List คำสั่ง `current = current.next` หมายถึงเลื่อนตัวแปร `current` จาก Node ปัจจุบันไปยัง Node ถัดไป ส่วน `current.data` ใช้อ่านค่าของ Node ที่กำลังอยู่

## การทำงานหลัก

| Operation | ความหมาย |
| --- | --- |
| `insert_front(value)` | เพิ่ม Node ไว้หน้าสุด |
| `insert_end(value)` | เพิ่ม Node ไว้ท้ายสุด |
| `delete_front()` | ลบ Node แรกและคืนข้อมูล |
| `delete_end()` | ลบ Node สุดท้ายและคืนข้อมูล |
| `search(value)` | ตรวจว่ามีข้อมูลนี้หรือไม่ |
| `display()` | แสดงข้อมูลจากหัวไปท้าย |
| `get_size()` | คืนจำนวน Node |

## โค้ดและคำอธิบายของแต่ละ Operation

โค้ดตัวเต็มอยู่ใน `Python/linked_list.py` ส่วนด้านล่างแยกดูว่าการทำงานแต่ละอย่างเชื่อม Node อย่างไร

### `insert_front(data)` — เพิ่มไว้หน้าสุด

```python
new_node = Node(data)
new_node.next = self.head
self.head = new_node
self.size += 1
```

สร้าง Node ใหม่ แล้วให้ `next` ของมันชี้ไปยังหัวเดิม จากนั้นย้าย `head` มาที่ Node ใหม่ เช่น `10 → 20` เมื่อเพิ่ม `5` ที่หน้า จะกลายเป็น `5 → 10 → 20`

### `insert_end(data)` — เพิ่มไว้ท้ายสุด

```python
new_node = Node(data)
if self.head is None:
    self.head = new_node
else:
    current = self.head
    while current.next is not None:
        current = current.next
    current.next = new_node
self.size += 1
```

ถ้า List ว่าง Node ใหม่จะเป็นหัวเลย ถ้ามีข้อมูลแล้ว `current` เดินไปจนถึง Node สุดท้าย แล้วเชื่อม `current.next` เข้ากับ Node ใหม่

### `delete_front()` — ลบตัวแรก

```python
if self.head is None:
    return None
removed_data = self.head.data
self.head = self.head.next
self.size -= 1
return removed_data
```

ถ้าว่างให้คืน `None` ถ้ามีข้อมูล ให้จำค่าของหัวไว้ก่อน แล้วเลื่อน `head` ไป Node ถัดไป ค่าที่ลบถูกส่งกลับให้ผู้เรียก

### `delete_end()` — ลบตัวท้าย

```python
if self.head is None:
    return None
if self.head.next is None:
    removed_data = self.head.data
    self.head = None
    self.size -= 1
    return removed_data

current = self.head
while current.next.next is not None:
    current = current.next
removed_data = current.next.data
current.next = None
self.size -= 1
return removed_data
```

มี 3 กรณี: List ว่างก็ไม่มีอะไรให้ลบ; มี Node เดียวให้ตั้ง `head` เป็น `None`; มีหลาย Node ให้เดินไปยัง Node ก่อนตัวท้าย แล้วตั้ง `next` ของมันเป็น `None` เพื่อตัดตัวท้ายออก

### `search(target)` — ค้นหาข้อมูล

```python
current = self.head
while current is not None:
    if current.data == target:
        return True
    current = current.next
return False
```

เริ่มจากหัว ตรวจ `data` ของแต่ละ Node แล้วเลื่อนไปด้วย `.next` ถ้าพบให้คืน `True`; ถ้าเดินถึง `None` แล้วยังไม่พบให้คืน `False`

### `get_size()` และ `display()`

```python
def get_size(self):
    return self.size

def display(self):
    current = self.head
    while current is not None:
        print(current.data, end=" -> ")
        current = current.next
    print("None")
```

`get_size()` คืนจำนวน Node ที่เก็บไว้ ส่วน `display()` เริ่มจาก `head` และแสดงข้อมูลไปทีละ Node จนถึง `None` ซึ่งบอกว่าจบ List แล้ว

## ตัวอย่างทีละขั้น

เริ่มต้น List ว่าง:

```text
head → None
```

เพิ่ม `10` ที่ท้าย: เพราะยังไม่มี Node, `head` จะชี้ไปที่ Node ใหม่

```text
head → [10 | None]
```

เพิ่ม `20` ที่ท้าย: เดินจาก `head` ไปจนถึง Node ที่ `next` เป็น `None` แล้วต่อ Node ใหม่เข้าไป

```text
head → [10 | next] → [20 | None]
```

เพิ่ม `5` ที่หน้า: ให้ `next` ของ Node ใหม่ชี้ไปยัง `head` เดิม แล้วเปลี่ยน `head` ให้ชี้มาที่ Node ใหม่

```text
head → [5 | next] → [10 | next] → [20 | None]
```

ลบหน้าสุด: เลื่อน `head` ไปยัง Node ถัดไป ข้อมูล `5` จึงหลุดออกจาก List

```text
head → [10 | next] → [20 | None]
```

## วิธีเดินดูข้อมูล

เริ่มจาก `head` แล้วตาม `next` ไปทีละ Node จนถึง `None`:

```python
current = head
while current is not None:
    print(current.data)
    current = current.next
```

ตัวแปร `current` ใช้เดินดูข้อมูล โดยไม่เปลี่ยน `head` ของ List

## ความเร็วโดยคร่าว ๆ
เพิ่มหรือลบหน้าสุดใช้เวลา `O(1)` เพราะเปลี่ยนแค่ `head` และลิงก์หนึ่งจุด ส่วนการค้นหา เดินแสดงผล เพิ่มท้าย หรือลบท้าย ต้องเดินตาม Node จึงใช้เวลา `O(n)` ในตัวอย่างนี้

## ไฟล์ตัวอย่าง

- [Python/linked_list.py](Python/linked_list.py) มีคอมเมนต์ภาษาไทยอธิบายขั้นตอน
- [Go/linked_list.go](Go/linked_list.go) และ [Rust/linked_list.rs](Rust/linked_list.rs) มีตัวอย่างการทำงานเดียวกัน
