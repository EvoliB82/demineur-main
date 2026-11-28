import requests

url = "http://127.0.0.1:5000/reveal"
data = {"row": 3, "col": 5}

reponse = requests.post(url, json=data)

print(reponse.status_code)
print(reponse.text)