
from gemini_module import generate_text_basic
from prompts import react_system_prompt
from sample_functions import get_weather
import json_helpers

# available actions:
available_actions = {
    "get_weather": get_weather,
}

prompt = """
should i take an umbrella when going out today in Texas?"""
response = generate_text_basic(prompt)
print(f"response from model:{response}")
json_function = json_helpers.extract_json_new(response)

print(f"extracted json from model response:{json_function}")