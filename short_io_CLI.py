import requests
import os

# configuration
API_KEY = os.getenv("SHORTIO_API_KEY")
DOMAIN = "halip26.s.gy"
API_URL = "https://api.short.io/links"


def create_short_link():

    print("\n================================")
    print("       HALIP SHORTENER")
    print("================================\n")

    # input original url
    original_url = input("Enter your long URL: ").strip()

    if not original_url.startswith(("http://", "https://")):
        print("\nError: Please enter a valid URL.")
        return

    # custom path
    path = input("Custom path (leave empty for automatic): ").strip()

    # title
    title = input("Link title (optional): ").strip()

    # request payload
    payload = {"originalURL": original_url, "domain": DOMAIN, "allowDuplicates": False}

    # optional fields
    if path:
        payload["path"] = path

    if title:
        payload["title"] = title

    headers = {
        "accept": "application/json",
        "content-type": "application/json",
        "Authorization": API_KEY,
    }

    try:
        response = requests.post(API_URL, json=payload, headers=headers, timeout=30)

        data = response.json()

        if response.ok and data.get("shortURL"):

            print("\n================================")
            print("       SUCCESS!")
            print("================================")

            print("Original URL :", original_url)
            print("Short URL    :", data["shortURL"])
            print("Custom Path  :", data.get("path", "Automatic"))

            print("================================\n")

        else:
            print("\nFailed to create short link!")
            print("Status:", response.status_code)
            print("Message:", data.get("message", data))

    except requests.exceptions.RequestException as error:
        print("\nConnection error:", error)


def main():

    if not API_KEY:
        print("Error: SHORTIO_API_KEY is not configured.")
        return

    while True:

        print("\n================================")
        print("       HALIP SHORTENER")
        print("================================")
        print("1. Create Short Link")
        print("2. Exit")
        print("================================")

        choice = input("Choose menu: ").strip()

        if choice == "1":
            create_short_link()

        elif choice == "2":
            print("\nThank you for using Halip Shortener!")
            break

        else:
            print("\nInvalid menu. Please try again.")


if __name__ == "__main__":
    main()
