import json
def load_raw_lines(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.readlines()
    except FileNotFoundError:
        print("[Error] could not find '{file_path}'")
        return[]
def clean_line(text):
    cleaned=text.replace("<br>", " ").replace("###", "".strip())
    return"".join(cleaned.split())
def build_dataset(raw_lines):
    valid_lines=[clean_line(line) for line in raw_lines if clean_line(line)!=""]
    structured_records=[]
    for idx, text in enumerate(valid_lines, 1):
        record={
            "chunk_id": f"doc_{idx:03d}",
            "content": text,
            "word_count": len(text.split()),
            "model_target":"gemini-2.5-flash"
        }
        structured_records.append(record)
    return structured_records
def save_to_json(data, output_path):
    with open(output_path, "w", encoding="utf-8") as json_file:
        json.dump(data, json_file, indent=4)
    print(f"Success! Saved {len(data)} cleaned records to'{output_path}'")
input_file="raw_notes.txt"
output_file="processed_dataset.json"
print("Starting data ingestion pipeline")
raw_data=load_raw_lines(input_file)
if raw_data:
    dataset=load_raw_lines(input_file)
    save_to_json(dataset, output_file)
    print("==== Preview of processed JSON dataset====")
    print(json.dumps(dataset, indent=2))


    