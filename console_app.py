import requests

URL = "http://127.0.0.1:8000/ask"

print("Gemini Console App (type exit to quit)\n")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        break

    response = requests.post(URL, json={"question": question})

    try:
        data = response.json()
    except Exception:
        print("❌ Backend error")
        print(response.text)
        continue

    if "answer" in data:
        print("Gemini:", data["answer"])
    else:
        print("❌ Error:", data)
