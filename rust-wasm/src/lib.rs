use wasm_bindgen::prelude::*;
use serde::{Deserialize, Serialize};
use regex::Regex;

#[wasm_bindgen]
extern "C" {
    fn alert(s: &str);
}

#[wasm_bindgen]
pub fn greet(name: &str) {
    alert(&format!("Hello, {}!", name));
}

#[derive(Serialize, Deserialize)]
pub struct LogError {
    pub error_type: String,
    pub message: String,
    pub line: Option<usize>,
}

#[wasm_bindgen]
pub fn parse_vercel_logs(logs: &str) -> JsValue {
    let mut errors = Vec::new();

    // Regex patterns for common Vercel deployment errors
    let error_patterns = vec![
        (r"Build failed", "Build Failed"),
        (r"Function invocation failed", "Function Invocation Failed"),
        (r"Out of memory", "Out of Memory Error"),
        (r"Timeout", "Timeout Error"),
        (r"Error:", "General Error"),
    ];

    for (pattern, error_type) in error_patterns {
        if let Ok(regex) = Regex::new(pattern) {
            for (line_num, line) in logs.lines().enumerate() {
                if regex.is_match(line) {
                    errors.push(LogError {
                        error_type: error_type.to_string(),
                        message: line.trim().to_string(),
                        line: Some(line_num + 1),
                    });
                }
            }
        }
    }

    serde_wasm_bindgen::to_value(&errors).unwrap()
}

#[wasm_bindgen]
pub fn initialize() {
    // Initialization function called from JS
}