package main

import "fmt"

type Node struct {
	data int
	next *Node
}

type LinkedList struct {
	head *Node
	size int
}

func (list *LinkedList) InsertFront(data int) {
	newNode := &Node{data: data, next: list.head}
	list.head = newNode
	list.size++
}

func (list *LinkedList) InsertEnd(data int) {
	newNode := &Node{data: data}
	if list.head == nil {
		list.head = newNode
	} else {
		current := list.head
		for current.next != nil {
			current = current.next
		}
		current.next = newNode
	}
	list.size++
}

func (list *LinkedList) DeleteFront() (int, bool) {
	if list.head == nil {
		return 0, false
	}
	data := list.head.data
	list.head = list.head.next
	list.size--
	return data, true
}

func (list *LinkedList) DeleteEnd() (int, bool) {
	if list.head == nil {
		return 0, false
	}
	if list.head.next == nil {
		data := list.head.data
		list.head = nil
		list.size--
		return data, true
	}

	current := list.head
	for current.next.next != nil {
		current = current.next
	}
	data := current.next.data
	current.next = nil
	list.size--
	return data, true
}

func (list *LinkedList) Search(target int) bool {
	for current := list.head; current != nil; current = current.next {
		if current.data == target {
			return true
		}
	}
	return false
}

func (list *LinkedList) GetSize() int {
	return list.size
}

func (list *LinkedList) Display() {
	for current := list.head; current != nil; current = current.next {
		fmt.Printf("%d -> ", current.data)
	}
	fmt.Println("None")
}

func main() {
	list := LinkedList{}
	list.InsertEnd(10)
	list.InsertEnd(20)
	list.InsertEnd(30)
	list.Display()

	list.InsertFront(5)
	list.Display()
	fmt.Println("พบ 20:", list.Search(20))

	if data, ok := list.DeleteFront(); ok {
		fmt.Println("ลบหน้า:", data)
	}
	if data, ok := list.DeleteEnd(); ok {
		fmt.Println("ลบท้าย:", data)
	}
	list.Display()
	fmt.Println("จำนวน Node:", list.GetSize())
}
