import requests


def fetch_user(username: str) -> dict:
    """
    Fetch GitHub user data.
    Returns a dictionary.
    """

    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            return response.json()

        else:
            print("User not found.")
            return {}

    except requests.exceptions.RequestException:
        print("Network error while fetching GitHub user.")
        return {}


def fetch_joke() -> tuple[str, str]:
    """
    Fetch a random joke.
    Returns (setup, punchline).
    """

    url = "https://official-joke-api.appspot.com/random_joke"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            joke = response.json()

            setup = joke["setup"]
            punchline = joke["punchline"]

            return setup, punchline

        else:
            print("Could not fetch joke.")
            return "", ""

    except requests.exceptions.RequestException:
        print("Network error while fetching joke.")
        return "", ""


def display_user(user: dict) -> None:
    """
    Print GitHub user card.
    """

    if not user:
        print("No user data available.")
        return

    print("\n===== GitHub User Card =====")
    print(f"Name      : {user.get('name')}")
    print(f"Username  : {user.get('login')}")
    print(f"Followers : {user.get('followers')}")
    print(f"Following : {user.get('following')}")
    print(f"Public Repos : {user.get('public_repos')}")
    print(f"Profile URL  : {user.get('html_url')}")
    print("============================")


# ---------------- Main Program ----------------

username = input("Enter GitHub username: ")

user_data = fetch_user(username)

display_user(user_data)

setup, punchline = fetch_joke()

print("\n===== Random Joke =====")
print("Setup:")
print(setup)

print("\nPunchline:")
print(punchline)