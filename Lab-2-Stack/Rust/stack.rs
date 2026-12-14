#[derive(Clone)]
struct ArrayStack {
    size: usize,
    data: Vec<i32>,
}

impl ArrayStack {
    fn new() -> Self {
        Self {
            size: 0,
            data: Vec::new(),
        }
    }

    fn push(&mut self, value: i32) {
        self.data.push(value);
        self.size += 1;
    }

    fn pop(&mut self) -> Option<i32> {
        let value = self.data.pop();
        if value.is_some() {
            self.size -= 1;
        }
        value
    }

    fn is_empty(&self) -> bool {
        self.size == 0
    }

    fn get_stack_top(&self) -> Option<i32> {
        self.data.last().copied()
    }

    fn get_size(&self) -> usize {
        self.size
    }

    fn print_stack(&self) {
        println!("{:?}", self.data);
    }
}

fn copy_stack(stack1: &ArrayStack, stack2: &mut ArrayStack) {
    *stack2 = stack1.clone();
}

fn is_parentheses_matching(expression: &str) -> bool {
    let mut stack = ArrayStack::new();

    for character in expression.chars() {
        if character == '(' {
            stack.push(1);
        } else if character == ')' && stack.pop().is_none() {
            return false;
        }
    }

    stack.is_empty()
}

fn main() {
    let mut stack1 = ArrayStack::new();
    stack1.push(10);
    stack1.push(20);
    stack1.push(30);
    stack1.print_stack();

    println!("บนสุด: {:?}", stack1.get_stack_top());
    println!("ขนาด: {}", stack1.get_size());
    println!("นำออก: {:?}", stack1.pop());
    stack1.print_stack();

    let mut stack2 = ArrayStack::new();
    copy_stack(&stack1, &mut stack2);
    print!("สำเนา: ");
    stack2.print_stack();
    println!("วงเล็บครบคู่: {}", is_parentheses_matching("((A+B)*C)"));
}
