struct Node {
    data: i32,
    next: Option<Box<Node>>,
}

struct LinkedList {
    head: Option<Box<Node>>,
    size: usize,
}

impl LinkedList {
    fn new() -> Self {
        Self { head: None, size: 0 }
    }

    fn insert_front(&mut self, data: i32) {
        let new_node = Box::new(Node {
            data,
            next: self.head.take(),
        });
        self.head = Some(new_node);
        self.size += 1;
    }

    fn insert_end(&mut self, data: i32) {
        let new_node = Box::new(Node { data, next: None });
        let mut current = &mut self.head;

        while let Some(node) = current {
            current = &mut node.next;
        }

        *current = Some(new_node);
        self.size += 1;
    }

    fn delete_front(&mut self) -> Option<i32> {
        self.head.take().map(|mut node| {
            self.head = node.next.take();
            self.size -= 1;
            node.data
        })
    }

    fn delete_end(&mut self) -> Option<i32> {
        if self.head.is_none() {
            return None;
        }

        if self.head.as_ref().unwrap().next.is_none() {
            let node = self.head.take().unwrap();
            self.size -= 1;
            return Some(node.data);
        }

        let mut current = self.head.as_mut().unwrap();
        while current.next.as_ref().unwrap().next.is_some() {
            current = current.next.as_mut().unwrap();
        }

        let last_node = current.next.take().unwrap();
        self.size -= 1;
        Some(last_node.data)
    }

    fn search(&self, target: i32) -> bool {
        let mut current = self.head.as_ref();
        while let Some(node) = current {
            if node.data == target {
                return true;
            }
            current = node.next.as_ref();
        }
        false
    }

    fn get_size(&self) -> usize {
        self.size
    }

    fn display(&self) {
        let mut current = self.head.as_ref();
        while let Some(node) = current {
            print!("{} -> ", node.data);
            current = node.next.as_ref();
        }
        println!("None");
    }
}

fn main() {
    let mut list = LinkedList::new();
    list.insert_end(10);
    list.insert_end(20);
    list.insert_end(30);
    list.display();

    list.insert_front(5);
    list.display();
    println!("พบ 20: {}", list.search(20));

    println!("ลบหน้า: {:?}", list.delete_front());
    println!("ลบท้าย: {:?}", list.delete_end());
    list.display();
    println!("จำนวน Node: {}", list.get_size());
}
