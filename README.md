# HALIP Link Converter

A collection of Python examples for creating Short.io links: a basic command-line
program, a Tkinter desktop app, an interactive command-line app, and a small
input-validation example.

## Requirements

- Python 3.8 or newer
- A Short.io account and API key
- A domain configured in Short.io

The desktop app uses Tkinter, which is included with most standard Python
installations. On some Linux distributions, Tkinter must be installed separately.

## Setup

Open a terminal in this project directory and install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a `.env` file in this directory and add your Short.io API key:

```text
SHORTIO_API_KEY=your_shortio_api_key
```

Keep the API key private. The `.env` file is excluded by `.gitignore`; do not
paste API keys into source files or commit them. The Short.io domain is currently
set to `halip26.s.gy` in the link-converter scripts. Update the `DOMAIN` value in
the relevant script if you want to use another domain.

## Programs

| File | Description |
| --- | --- |
| `1_error_handler.py` | Small standalone example of handling invalid integer input with `try`/`except`. It does not call Short.io. |
| `2_link_converter.py` | Basic command-line link creator. Prompts for the original URL, optional custom path and title, and comma-separated tags. |
| `3_link_converter_tkinter.py` | Tkinter desktop app with fields for the original URL, optional path and title, and comma-separated tags. On success, it displays and copies the short link to the clipboard. |
| `long_ver_link_converter.py` | Interactive command-line app with a menu, HTTP/HTTPS URL validation, and more detailed request error messages. |

The link-converter scripts read `SHORTIO_API_KEY` from `.env`. The shorter
command-line script and Tkinter app use Short.io's public link endpoint; the
longer command-line app uses `/links`. Make sure the API key you configure has
the permissions required for the endpoint used by the script.

## Run

Run one of the link converters from the project directory:

```powershell
python 2_link_converter.py
```

```powershell
python 3_link_converter_tkinter.py
```

```powershell
python long_ver_link_converter.py
```

Run the error-handling example separately:

```powershell
python 1_error_handler.py
```