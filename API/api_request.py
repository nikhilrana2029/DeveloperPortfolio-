import requests
import json

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print("API Request Successful")
    print(json.dumps(data, indent=4))
else:
    print("Error:", response.status_code)
