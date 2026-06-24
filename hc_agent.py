#hardcoded agent
from gemini_module import generate_text_basic
from sample_functions import get_weather
current_weather=get_weather("California")

prompt=f"""
should i take an umbrella when going out in california based on the weather conditions:{current_weather}? """

response=generate_text_basic(prompt)

print(response)