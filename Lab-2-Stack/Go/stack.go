package main

import "fmt"

type ArrayStack struct {
	size int
	data []int
}

func (s *ArrayStack) Push(value int) {
	s.data = append(s.data, value)
	s.size++
}

func (s *ArrayStack) Pop() (int, bool) {
	if s.IsEmpty() {
		return 0, false
	}

	last := s.data[s.size-1]
	s.data = s.data[:s.size-1]
	s.size--
	return last, true
}

func (s *ArrayStack) IsEmpty() bool {
	return s.size == 0
}

func (s *ArrayStack) GetStackTop() (int, bool) {
	if s.IsEmpty() {
		return 0, false
	}
	return s.data[s.size-1], true
}

func (s *ArrayStack) GetSize() int {
	return s.size
}

func (s *ArrayStack) PrintStack() {
	fmt.Println(s.data)
}

func copyStack(stack1 *ArrayStack, stack2 *ArrayStack) {
	stack2.data = append([]int{}, stack1.data...)
	stack2.size = stack1.size
}

func isParenthesesMatching(expression string) bool {
	stack := ArrayStack{}

	for _, character := range expression {
		if character == '(' {
			stack.Push(1)
		} else if character == ')' {
			if _, ok := stack.Pop(); !ok {
				return false
			}
		}
	}

	return stack.IsEmpty()
}

func main() {
	stack1 := ArrayStack{}
	stack1.Push(10)
	stack1.Push(20)
	stack1.Push(30)
	stack1.PrintStack()

	if top, ok := stack1.GetStackTop(); ok {
		fmt.Println("บนสุด:", top)
	}
	if value, ok := stack1.Pop(); ok {
		fmt.Println("นำออก:", value)
	}
	stack1.PrintStack()

	stack2 := ArrayStack{}
	copyStack(&stack1, &stack2)
	fmt.Print("สำเนา: ")
	stack2.PrintStack()
	fmt.Println("วงเล็บครบคู่:", isParenthesesMatching("((A+B)*C)"))
}
