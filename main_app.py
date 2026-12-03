import json
from ai_helpers import clean_prompt, estimate_tokens, format_gemini_message
raw_user_input=" Explain how python module work<br>in AI projects"
clean=clean_prompt(raw_user_input)
tokens=estimate_tokens(clean)
gemini_message=format_gemini_message("user", raw_user_input)
print("====Modular Ai pipeline Output====")
print(f"clean_prompt: {clean}")
print(f"estimate_tokens: ~{tokens} tokens")
print("\n formattef gemini payload:")
print(json.dumps(gemini_message, indent=2))