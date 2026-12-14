fn add(a: i32, b: i32) -> i32 {
    a + b
}

fn show_sum(a: i32, b: i32) {
    println!("ผลบวก: {}", a + b);
}

fn main() {
    println!("บวกด้วย return: {}", add(2, 3));
    show_sum(2, 3);
}
