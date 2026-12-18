use std::thread;

fn main() {
    let values = vec![1, 2, 3, 4];
    let worker = thread::spawn(move || values.into_iter().sum::<i32>());
    assert_eq!(worker.join().expect("worker panicked"), 10);
    println!("Rust runtime validation passed");
}
