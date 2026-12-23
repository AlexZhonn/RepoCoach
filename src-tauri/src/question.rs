#[tauri::command]
pub fn get_question() -> String {
    "Why did you choose Redis for Cr4ck?".to_string()
}
