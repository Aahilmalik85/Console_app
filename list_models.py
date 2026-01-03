import os
import requests

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

url = f"https://generativelanguage.googleapis.com/v1/models?key={GEMINI_API_KEY}"

response = requests.get(url)

print("Status:", response.status_code)
print(response.text)
