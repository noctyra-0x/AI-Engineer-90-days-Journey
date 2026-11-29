import json
def safe_file_text(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"[warning] file not found: '{file_path}'. returning empty text")
        return ""
def safe_load_json(file_path, default_data=None):
    if default_data is None:
        default_data={}
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"[warning] congf file '{file_path}'not found. using default parameter")
        return default_data
    except json.JSONDecodeError as err:
        print("[Error]")
        print("Falling back to default parameer")
        return default_data
    print("===Missing text file===")
    text_content=safe_read_text("non_existance_notes.txt")
    print(f"Returned content: {repr(text_content)}\n")
broken_json_path = "broken_config.json"
with open(broken_json_path, "w", encoding="utf-8") as file:
    file.write('{"model": "gemini-2.5-flash", "temperature": }') 

print("===  Corrupted JSON File ===")
fallback_config = {"model": "gemini-2.5-flash", "temperature": 0.5}
config = safe_load_json(broken_json_path, default_data=fallback_config)
print(f"Active Config Loaded: {config}\n")
print("=== TEST 3: Valid JSON File ===")
valid_data = safe_load_json("Day-10/api_payload.json")
if valid_data:
    print(f"Successfully loaded model: {valid_data.get('model')}")
