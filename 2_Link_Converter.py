import requests
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("SHORTIO_API_KEY")
BASE_URL = "https://api.short.io/links/public"


def shorten_link(link, path, title, tags):

    payload = {
        "originalURL": link,
        "domain": "halip26.s.gy",
        "path": path,
        "title": title,
        "tags": [tag.strip() for tag in tags.split(",") if tag.strip()],
    }

    headers = {"Authorization": API_KEY}

    request = requests.post(BASE_URL, json=payload, headers=headers)

    data = request.json()

    print("")

    if data.get("success"):

        short_link = data["shortURL"]

        print(f'Title : {data.get("title", title)}')
        print(f"Link  : {short_link}")

        if data.get("duplicate"):
            print("Note  : Custom path already exists.")

    else:
        print("Error:", data)


link = input("Insert the link : ")
path = input("Custom path (leave empty for automatic): ")
title = input("Link title (optional): ")
tags = input("Tags (separate with comma, optional): ")

shorten_link(link, path, title, tags)
