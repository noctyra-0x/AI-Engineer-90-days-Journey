import json
api_payload ={
    "model": "gemini-2.5-flash",
    "generationConfig": {
        "temperature": 0.5
    },
    "systemInstruction":{
        "parts":[{"text": "Uhh are helpful AI assistant"}]
    },
    "contents":[
        {
            "role": "user",
            "parts":[{"text": "Explain why JSON is imp for AI API's"}]

        }
    ]

}
file_path="api_paylaod.json"
with open(file_path, "w") as json_file:
    json.dump(api_payload, json_file, indent=4)
print(f"Saved structured gemini payload to {file_path}")
with open(file_path, "r") as json_file:
    loaded_data= json.load(json_file)

print("-----Loaded data from JSON file-----")
print(f"Model used: {loaded_data['model']}")
print(f"User Prompt: {loaded_data['contents'][0]['parts'][0]['text']}")
json_string= json.dumps(loaded_data, indent=2)
print("\n Raw Json format String")
print(json_string)