raw_lines=[
    " What is machine learning \n",
    "What neutral network \n",
    "What is AI system? \n"
]
cleaned_prompt=[line.strip().lower() for line in raw_lines if line.strip !=""]
print("===Cleaned Prompt===")
for prompt in cleaned_prompt:
    print(f"-{prompt}")
long_prompt= [p for p in cleaned_prompt if len(p.split())>3]
print(f"\n Prompt with > 3 words ({len(long_prompt)} found): {long_prompt}")
chat_history=[
    {"role": " user", "text": " Hey Gemini"},
    {"role": " model", "text": " Hey How can i help uhh"},
    {"role": " user", "text": " Teach me about data transformation"},
    {"role": " model", "text": "Okey, sure! Let the breakdown"}
]
user_messages=[message["text"] for message in chat_history if message["role"] =="user" ]
print("===Extracted user message===")
print(user_messages)


