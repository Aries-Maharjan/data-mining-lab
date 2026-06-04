import requests
response=requests.get("https://openai.com")
print(response.status_code)