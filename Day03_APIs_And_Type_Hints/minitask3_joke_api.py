import requests

response = requests.get(
    "https://official-joke-api.appspot.com/random_joke"
)

if response.status_code == 200:

    data = response.json()

    print("Setup:", data["setup"])
    print("Punchline:", data["punchline"])

else:
    print("Failed to fetch joke.")