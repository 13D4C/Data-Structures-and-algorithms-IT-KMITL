class Node:
    def __init__(self, data):
        self.data = data  # เก็บค่าของ Node
        self.next = None  # ชี้ไป Node ถัดไป; None คือไม่มี Node ถัดไป


class LinkedList:
    def __init__(self):
        self.head = None  # จุดเริ่มต้นของ List
        self.size = 0  # จำนวน Node ใน List

    def insert_front(self, data):
        new_node = Node(data)  # สร้าง Node ใหม่
        new_node.next = self.head  # ต่อ Node ใหม่เข้ากับหัวเดิม
        self.head = new_node  # ย้าย head มาที่ Node ใหม่
        self.size += 1  # เพิ่มจำนวน Node

    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:  # ถ้า List ว่าง Node ใหม่นี้เป็นตัวแรก
            self.head = new_node
        else:
            current = self.head  # เริ่มเดินจาก Node แรก
            while current.next is not None:  # เดินจนถึง Node สุดท้าย
                current = current.next
            current.next = new_node  # ต่อ Node ใหม่ไว้ท้ายสุด

        self.size += 1  # เพิ่มจำนวน Node

    def delete_front(self):
        if self.head is None:  # ไม่มี Node ให้ลบ
            return None

        removed_data = self.head.data  # เก็บค่าก่อนเลื่อน head
        self.head = self.head.next  # ข้าม Node แรกไปยังตัวถัดไป
        self.size -= 1  # ลดจำนวน Node
        return removed_data

    def delete_end(self):
        if self.head is None:  # List ว่าง
            return None

        if self.head.next is None:  # มี Node เดียว
            removed_data = self.head.data
            self.head = None
            self.size -= 1  # List กลับเป็นว่าง
            return removed_data

        current = self.head
        while current.next.next is not None:  # หยุดที่ Node ก่อนตัวสุดท้าย
            current = current.next

        removed_data = current.next.data
        current.next = None  # ตัด Node สุดท้ายออก
        self.size -= 1  # ลดจำนวน Node
        return removed_data

    def search(self, target):
        current = self.head  # เริ่มค้นหาจาก Node แรก
        while current is not None:
            if current.data == target:  # พบค่าที่ต้องการ
                return True
            current = current.next  # ไปยัง Node ถัดไป
        return False  # เดินจนครบแล้วยังไม่พบ

    def get_size(self):
        return self.size  # คืนจำนวน Node ปัจจุบัน

    def display(self):
        current = self.head  # ใช้ตัวแปรเดิน โดยไม่เปลี่ยน head
        values = []  # เก็บข้อความเพื่อแสดงผลต่อกัน
        while current is not None:
            values.append(str(current.data))  # เพิ่มข้อมูล Node นี้
            current = current.next  # เดินไป Node ถัดไป
        print(" -> ".join(values) + " -> None")  # None แสดงจุดจบของ List


if __name__ == "__main__":
    linked_list = LinkedList()
    linked_list.insert_end(10)
    linked_list.insert_end(20)
    linked_list.insert_end(30)
    linked_list.display()  # 10 -> 20 -> 30 -> None

    linked_list.insert_front(5)
    linked_list.display()  # 5 -> 10 -> 20 -> 30 -> None

    print("พบ 20:", linked_list.search(20))
    print("ลบหน้า:", linked_list.delete_front())
    print("ลบท้าย:", linked_list.delete_end())
    linked_list.display()  # 10 -> 20 -> None
    print("จำนวน Node:", linked_list.get_size())
