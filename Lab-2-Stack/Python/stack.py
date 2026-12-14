class ArrayStack:
    def __init__(self):
        self.size = 0
        self.data = []

    def push(self, input_data):
        if isinstance(input_data, str):
            try:
                number = float(input_data)
                input_data = int(number) if number.is_integer() else number
            except ValueError:
                pass

        self.data.append(input_data)
        self.size += 1

    def pop(self):
        if self.is_empty():
            print("Underflow: Cannot pop data from an empty list")
            return None

        self.size -= 1
        return self.data.pop()

    def is_empty(self):
        return self.size == 0

    def get_stack_top(self):
        if self.is_empty():
            print("Underflow: Cannot get stack top from an empty list")
            return None
        return self.data[-1]

    def get_size(self):
        return self.size

    def print_stack(self):
        print(self.data)


def copy_stack(stack1, stack2):
    stack2.data = stack1.data.copy()
    stack2.size = stack1.size


def is_parentheses_matching(expression):
    stack = ArrayStack()

    for character in expression:
        if character == "(":
            stack.push(character)
        elif character == ")":
            if stack.pop() is None:
                return False

    return stack.is_empty()


if __name__ == "__main__":
    stack1 = ArrayStack()
    stack1.push(10)
    stack1.push(20)
    stack1.push(30)
    stack1.print_stack()
    print("บนสุด:", stack1.get_stack_top())
    print("นำออก:", stack1.pop())
    stack1.print_stack()

    stack2 = ArrayStack()
    copy_stack(stack1, stack2)
    print("สำเนา:", end=" ")
    stack2.print_stack()

    print("วงเล็บครบคู่:", is_parentheses_matching("((A+B)*C)"))
