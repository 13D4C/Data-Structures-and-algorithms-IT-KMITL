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
