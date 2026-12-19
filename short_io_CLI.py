import os
import requests

from dotenv import load_dotenv
from urllib.parse import urlparse

# ==========================================
# CONFIGURATION
# ==========================================

# load environment variables from .env
load_dotenv()
API_KEY = os.getenv("SHORTIO_API_KEY")
DOMAIN = "halip26.s.gy"
# secret key: /links
# public key: /links/public
API_URL = "https://api.short.io/links"

TIMEOUT = 30

# ==========================================
# DISPLAY
# ==========================================


def print_header():
    print("\n" + "=" * 45)
    print("             HALIP SHORTENER")
    print("=" * 45)


def pause():
    input("\nPress Enter to continue...")


# ==========================================
# URL VALIDATION
# ==========================================


def validate_url(url):
    parsed = urlparse(url)
    return (
        parsed.scheme in ("http", "https")
        and bool(parsed.netloc)
        and "." in parsed.netloc
    )


# ==========================================
# CREATE SHORT LINK
# ==========================================


def create_short_link():
    print_header()
    print("CREATE NEW SHORT LINK")
    print("-" * 45)

    # original url
    original_url = input("\nEnter your long URL: ").strip()

    if not validate_url(original_url):
        print("\n[ERROR] Invalid URL!")
        print("Please enter a valid HTTP or HTTPS URL.")
        return

    # custom path
    print("\nLeave empty for automatic path.")
    path = input("Custom path: ").strip().strip("/")

    # title
    title = input("Link title (optional): ").strip()

    # tags
    tags_input = input("Tags (separate with comma, optional): ").strip()
    tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]

    # request payload
    payload = {"originalURL": original_url, "domain": DOMAIN}
    if path:
        payload["path"] = path
    if title:
        payload["title"] = title
    if tags:
        payload["tags"] = tags

    # request headers
    headers = {
        "Authorization": API_KEY,
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    print("\nCreating short link...")
    try:

        response = requests.post(
            API_URL, json=payload, headers=headers, timeout=TIMEOUT
        )
        # parse response
        try:
            data = response.json()
        except ValueError:
            data = {}

        # success
        if response.ok and data.get("shortURL"):
            print("\n" + "=" * 45)
            print("             SUCCESS!")
            print("=" * 45)
            print("\nOriginal URL :", original_url)
            print("Short URL    :", data["shortURL"])
            print("Custom Path  :", data.get("path") or "Automatic")
            if title:
                print("Title        :", title)
            if tags:
                print("Tags         :", ", ".join(tags))
            print("\n" + "=" * 45)

        else:
            print("\n[ERROR] Failed to create short link!")
            print("Status Code:", response.status_code)
            message = data.get("message") or data.get("error") or response.text
            print("Message:", message)
            if response.status_code == 401:
                print("\nPossible causes:")
                print("- Invalid API Key")
                print("- Wrong API Key type")
                print("- Incorrect API endpoint")
            elif response.status_code == 403:

                print("\nAccess denied. Check your API permissions.")
            elif response.status_code == 409:
                print("\nCustom path may already exist.")
    except requests.exceptions.Timeout:
        print("\n[ERROR] Request timed out!")
    except requests.exceptions.ConnectionError:

        print("\n[ERROR] Internet connection problem!")
    except requests.exceptions.RequestException as error:
        print("\n[ERROR]", error)


# ==========================================
# MAIN MENU
# ==========================================
def main():

    # check api key
    if not API_KEY:
        print("\n[ERROR] API KEY NOT FOUND!")
        print("Please check your .env file.")

        return

    print("\nAPI Key successfully loaded!")

    while True:
        print_header()

        print("1. Create Short Link")
        print("2. Exit")

        print("=" * 45)

        choice = input("Choose menu: ").strip()

        if choice == "1":
            create_short_link()
            pause()
        elif choice == "2":
            print("\nThank you for using HALIP SHORTENER!")
            break
        else:
            print("\n[ERROR] Invalid menu choice!")
            pause()


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nApplication closed.")
