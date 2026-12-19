import requests
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("SHORTIO_API_KEY")
BASE_URL = "https://api.short.io/links/public"


def shorten_link(link, name):

    payload = {"originalURL": link, "domain": "halip26.s.gy", "path": name}

    headers = {"Authorization": API_KEY}

    request = requests.post(BASE_URL, json=payload, headers=headers)

    data = request.json()

    try:
        title = data["title"]
        short_link = data["shortURL"]

        print("")
        print(f"Title : {title}")
        print(f"Link  : {short_link}")

    except (KeyError, TypeError):
        print("Error:", data)


link = input("Insert the link: ")
name = input("Give the custom name: ")

shorten_link(link, name)
