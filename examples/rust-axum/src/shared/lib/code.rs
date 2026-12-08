use std::sync::Arc;

const ALPHABET: &[u8] = b"abcdefghijkmnpqrstuvwxyz23456789";

/// The code generator is a dependency, so a test can fix the code.
pub type NewCode = Arc<dyn Fn() -> String + Send + Sync>;

/// A random short code, such as "k3x9q2".
pub fn new_code() -> String {
    let mut bytes = [0u8; 6];
    getrandom::fill(&mut bytes).expect("random bytes");
    bytes.iter().map(|byte| ALPHABET[*byte as usize % ALPHABET.len()] as char).collect()
}
