//! Public API for the `safia` crate.

static DAD_JOKES: [&str; 5] = [
    "Why don't skeletons fight each other? They don't have the guts.",
    "I only know 25 letters of the alphabet. I don't know y.",
    "I used to hate facial hair, but then it grew on me.",
    "I would avoid the sushi if I were you. It's a little fishy.",
    "Want to hear a construction joke? I'm still working on it.",
];

static PROVERBS: [&str; 5] = [
    "A stitch in time saves nine.",
    "Where there is no counsel, plans fail; but with many advisers they succeed.",
    "Slow and steady wins the race.",
    "Do not count your chickens before they hatch.",
    "When spider webs unite, they can tie up a lion.",
];

fn pick(choices: &[&'static str]) -> &'static str {
    use std::time::{SystemTime, UNIX_EPOCH};

    let timestamp = SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .unwrap_or_default();
    let idx =
        ((timestamp.as_secs() as usize) ^ (timestamp.subsec_nanos() as usize)) % choices.len();
    choices[idx]
}

/// Return a dad joke.
pub fn joke() -> &'static str {
    pick(&DAD_JOKES)
}

/// Return a proverb.
pub fn wisdom() -> &'static str {
    pick(&PROVERBS)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn joke_returns_known_joke() {
        assert!(DAD_JOKES.contains(&joke()));
    }

    #[test]
    fn wisdom_returns_known_proverb() {
        assert!(PROVERBS.contains(&wisdom()));
    }
}
