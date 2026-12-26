impl Solution {
    pub fn toggle_light_bulbs(bulbs: Vec<i32>) -> Vec<i32> {
        let mut state = [false; 101];

        for bulb in bulbs {
            state[bulb as usize] ^= true;
        }

        (1..=100)
            .filter(|&i| state[i as usize])
            .collect()
    }
}