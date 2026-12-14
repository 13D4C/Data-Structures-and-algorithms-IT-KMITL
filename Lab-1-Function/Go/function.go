package main

import "fmt"

func add(a int, b int) int {
	return a + b
}

func showSum(a int, b int) {
	fmt.Println("ผลบวก:", a+b)
}

func main() {
	fmt.Println("บวกด้วย return:", add(2, 3))
	showSum(2, 3)
}
