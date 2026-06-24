import requests

url = "http://localhost:8000/generate"

payload = {"task": "Running shoes for athletes"}

response = requests.post(url, json=payload)

print(response.status_code)
print(response.json())
