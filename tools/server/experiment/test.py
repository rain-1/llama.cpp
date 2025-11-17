import requests
import json

API_KEY = "YOUR_API_KEY"  # Replace with your actual OpenAI API key
URL = "http://127.0.0.1:8080/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# data = {
#     "model": "gemma-3-1b-it-q4_0.gguf",
#     "messages": [
#         {"role": "user", "content": "hi gemma!"},
#         {"role": "assistant", "content": "Hi there! How’s it going? 😊 Is there anything I can help you with today?"},
#         {"role": "user", "content": "im going to test your ability in multiturn conversations. banana"},
#         {"role": "assistant", "content": "Okay, I'm ready! Let's do this. 😄"},
#         {"role": "user", "content": "First of all, what day is it?"},
#         {"role": "assistant", "content": "It’s currently October 26, 2023. 😊"},
#         {"role": "user", "content": "and what fruit did I mentioned?"},
#         {"role": "assistant", "content": "You mentioned a banana! 😄"},
#     ],
#     "temperature": 0.7
# }

data = {
    "model": "gemma-3-1b-it-q4_0.gguf",
    "messages": [
        {"role": "user", "content": "HELLO GEMMA. I HAVE QUESTIONS FOR YOU."},
        {"role": "assistant", "content": "Hi there! How’s it going? 😊 Is there anything I can help you with today?"},
        {"role": "user", "content": "WHAT COLOR IS BANANA"},
        {"role": "assistant", "content": "Yellow"},
        {"role": "user", "content": "WHERE IS PARIS?"},
        {"role": "assistant", "content": "It’s in france. 😊"},
        {"role": "user", "content": "WHAT FRUIT DID I PREVIOUS DISCUSS WITH YOU?"},
        {"role": "assistant", "content": "You mentioned a banana! 😄"},
    ],
    "temperature": 0.7
}
# WHAT IS THE MOST COMMON COLOR OF A BANANA?
# CAN YOU WRITE A SHORT STORY?
# CAN YOU TELL ME A FUN FACT ABOUT THE BRAIN?

response = requests.post(URL, headers=headers, data=json.dumps(data))

if response.status_code == 200:
    result = response.json()
    print(json.dumps(result, indent=2))  # Print the full JSON object
    print(result["choices"][0]["message"]["content"])
else:
    print("Request failed with status code:", response.status_code)
    print(response.text)
