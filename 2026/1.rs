use std::{collections::HashMap, fs};
fn main() {
    let contents = fs::read_to_string("input_day1.txt").expect("fail");
    let mut m: HashMap<&str, u8> = HashMap::new();
    for elem in contents.split('\n') {
        if elem < "0" {
            continue;
        }
        let n = m.entry(elem).or_insert(0);
        *n += 1;
    }
    let mut top_3 = [(0, 0), (0, 0), (0, 0)];
    let mut bot_3 = [(0, 10), (0, 10), (0, 10)];
    for (&k, &v) in &m {
        if top_3[0].1 < v {
            top_3[0] = (k.parse().unwrap(), v);
            top_3.sort_unstable_by_key(|f| f.1);
        }
        if bot_3[2].1 > v {
            bot_3[2] = (k.parse().unwrap(), v);
            bot_3.sort_unstable_by_key(|f| f.1);
        }
    }
    let mut res1 = 1;
    let mut res2 = 1;
    for i in 0..3 {
        res1 *= top_3[i].0;
        res2 *= bot_3[i].0;
    }
    println!("{res1:?}");
    println!("{res2:?}");
}
