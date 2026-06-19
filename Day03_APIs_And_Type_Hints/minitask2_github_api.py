import requests

response = requests.get(
    "https://api.github.com/users/octocat"
)

if response.status_code == 200:

    data = response.json()

    print("Name:", data["name"])
    print("Location:", data["location"])
    print("Public Repositories:", data["public_repos"])
    print("Created At:", data["created_at"])

else:
    print("Request Failed")