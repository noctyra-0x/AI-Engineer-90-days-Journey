def clean_ai_text(raw_text):
    text= raw_text.strip()
    text=text.replace("<br>", " ").replace("###", "")
    text= text.lower()
    words= text.split()
    cleaned_text=" ".join(words)
    return cleaned_text
messy_prompt= "  ### Explain what's the <br> in simple terms! \n"
print("====Raw Simple text===")
print(repr(messy_prompt))
final_prompt=clean_ai_text(messy_prompt)
print("===Cleaned Final Text====")
print(repr(final_prompt))
print(f"word count: {len(final_prompt.split())}words")

