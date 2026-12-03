def clean_prompt(raw_text):
    clean=raw_text.replace("<br>"," ").strip()
    return " ".join(clean.split())
def estimate_tokens(text):
    word_count= len(text.split())
    return int(word_count * 1.3)
def format_gemini_message(role, text):
    return{
        "role": role,
        "parts":[{"text": clean_prompt(text)}]
    }