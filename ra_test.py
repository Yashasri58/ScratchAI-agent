#hardcoded agent
from gemini_module import generate_text_basic
from prompts import react_system_prompt



prompt=f"""
should i take an umbrella when going out today in Texas?"""
response=generate_text_basic(prompt)
print(response)