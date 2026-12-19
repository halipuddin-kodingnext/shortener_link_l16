import tkinter as tk
import requests
import pyperclip
import tkinter.messagebox as msgbox
import os

from dotenv import load_dotenv

# load environment variables
load_dotenv()

API_KEY = os.getenv("SHORTIO_API_KEY")
BASE_URL = "https://api.short.io/links/public"
DOMAIN = "halip26.s.gy"


# define a function
def shorten_link():

    link_input = insert_link.get().strip()
    path_input = insert_path.get().strip().strip("/")
    title_input = insert_title.get().strip()
    tags_input = insert_tags.get().strip()

    # check input
    if not link_input:
        msgbox.showerror("Error", "Please insert your original link!")
        return

    if not API_KEY:
        msgbox.showerror("Error", "API Key not found! Check your .env file.")
        return

    # create payload
    payload = {"originalURL": link_input, "domain": DOMAIN}

    if path_input:
        payload["path"] = path_input
    if title_input:
        payload["title"] = title_input
    if tags_input:
        payload["tags"] = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
    # request headers
    headers = {"Authorization": API_KEY, "Content-Type": "application/json"}

    try:
        request = requests.post(BASE_URL, json=payload, headers=headers, timeout=30)
        data = request.json()
        if request.ok and data.get("success"):
            short_link = data["shortURL"]
            link_result.config(text=short_link)
            pyperclip.copy(short_link)

            msgbox.showinfo(
                "Link Successfully Generated",
                f"Your short link has been generated!\n\n"
                f"Title: {data.get('title', title_input)}\n"
                f"Link: {short_link}\n\n"
                f"The link has been copied automatically.",
            )

        else:
            error_message = data.get("message", data.get("error", str(data)))
            msgbox.showerror(
                "Error",
                f"Failed to generate short link!\n\n"
                f"Status: {request.status_code}\n"
                f"Message: {error_message}",
            )

    except requests.exceptions.RequestException as error:
        msgbox.showerror("Connection Error", str(error))
    except ValueError:
        msgbox.showerror("Error", "Invalid response from Short.io.")


# create window
window = tk.Tk()
window.title("HALIP - Link Converter")
window.geometry("500x470")
window.resizable(False, False)

# widgets
title_label = tk.Label(window, text="HALIP LINK CONVERTER", font=("Arial", 20, "bold"))
label_link = tk.Label(window, text="Insert your original link:", font=("Arial", 11))
insert_link = tk.Entry(window, width=55)
label_path = tk.Label(
    window, text="Custom path (leave empty for automatic):", font=("Arial", 11)
)
insert_path = tk.Entry(window, width=55)
label_title = tk.Label(window, text="Link title (optional):", font=("Arial", 11))
insert_title = tk.Entry(window, width=55)
label_tags = tk.Label(
    window, text="Tags (separate with comma, optional):", font=("Arial", 11)
)

insert_tags = tk.Entry(window, width=55)
button_generate = tk.Button(
    window,
    text="Generate Short Link",
    font=("Arial", 11, "bold"),
    bg="green",
    fg="white",
    command=shorten_link,
)
link_result = tk.Button(window, text="", font=("Arial", 11), fg="blue", wraplength=450)


# placement
title_label.pack(pady=15)
label_link.pack(anchor="w", padx=25)
insert_link.pack(pady=5)
label_path.pack(anchor="w", padx=25)
insert_path.pack(pady=5)
label_title.pack(anchor="w", padx=25)
insert_title.pack(pady=5)
label_tags.pack(anchor="w", padx=25)
insert_tags.pack(pady=5)
button_generate.pack(pady=15)
link_result.pack(pady=5)


# run application
window.mainloop()
