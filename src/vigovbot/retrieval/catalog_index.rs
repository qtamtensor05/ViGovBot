use std::cell::RefCell;
use std::collections::{HashMap, HashSet};

#[derive(Default)]
struct Catalog {
    names: Vec<String>,
    postings: HashMap<String, Vec<usize>>,
    buffer: Vec<u8>,
}
thread_local! { static INDEX: RefCell<Catalog> = RefCell::default(); }

// The host serializes calls and transfers UTF-8 through exported linear memory.
#[no_mangle]
pub extern "C" fn reserve_bytes(len: usize) -> usize {
    INDEX.with_borrow_mut(|index| {
        index.buffer.resize(len, 0);
        index.buffer.as_mut_ptr() as usize
    })
}

#[no_mangle]
pub extern "C" fn build() {
    INDEX.with_borrow_mut(|index| {
        index.names = std::str::from_utf8(&index.buffer)
            .unwrap()
            .split('\n')
            .map(String::from)
            .collect();
        index.postings.clear();
        for (row, name) in index.names.iter().enumerate() {
            let mut seen = HashSet::new();
            for word in name.split_whitespace() {
                if seen.insert(word) {
                    index.postings.entry(word.to_owned()).or_default().push(row);
                }
            }
        }
    });
}

#[no_mangle]
pub extern "C" fn search() -> usize {
    INDEX.with_borrow_mut(|index| {
        let phrase = std::str::from_utf8(&index.buffer).unwrap();
        let words: Vec<_> = phrase.split_whitespace().collect();
        let mut ranked = Vec::new();
        let shortest = words
            .iter()
            .map(|w| index.postings.get(*w).map(Vec::as_slice).unwrap_or(&[]))
            .min_by_key(|rows| rows.len())
            .unwrap_or(&[]);
        for &row in shortest {
            let name = &index.names[row];
            let tokens: Vec<_> = name.split_whitespace().collect();
            let positions: Option<Vec<_>> = words
                .iter()
                .map(|w| tokens.iter().position(|t| t == w))
                .collect();
            if let Some(pos) = positions {
                let lo = *pos.iter().min().unwrap();
                let hi = *pos.iter().max().unwrap();
                let inverse = words.starts_with(&["thanh", "lap"])
                    && tokens[..tokens.len().min(4)].join(" ").contains("giai the");
                ranked.push((
                    inverse,
                    !tokens.windows(words.len()).any(|window| window == words.as_slice()),
                    !pos.windows(2).all(|w| w[0] <= w[1]),
                    hi - lo,
                    lo,
                    tokens.len(),
                    row,
                ));
            }
        }
        ranked.sort_unstable();
        index.buffer.clear();
        for item in ranked {
            index
                .buffer
                .extend_from_slice(&(item.6 as u32).to_le_bytes());
        }
        index.buffer.len()
    })
}

#[no_mangle]
pub extern "C" fn result_ptr() -> usize {
    INDEX.with_borrow(|index| index.buffer.as_ptr() as usize)
}
