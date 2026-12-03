# Amazon Price Tracker

A Python script that checks the price of a product on Amazon with **web scraping** and sends an **e-mail alert** via SMTP when the price drops below a target value. It can run automatically every day (e.g. with Windows Task Scheduler or a cron job).

## Features

- Scrapes product title and price with Requests and BeautifulSoup
- Compares the price with a target price
- Sends an e-mail via SMTP (Gmail app password)
- All personal data is loaded from environment variables

## Tech stack

Python, Requests, BeautifulSoup, lxml, smtplib, python-dotenv

## Setup

```bash
git clone <repo-url>
cd <repo-folder>
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in your own values. The `.env` file is ignored by Git, so no keys or passwords end up on GitHub.

Run:

```bash
python main.py
```

## Kurzbeschreibung (Deutsch)

Python-Skript, das den Preis eines Amazon-Produkts per Web-Scraping prüft und eine E-Mail schickt, wenn der Preis unter einen Zielwert fällt. Zugangsdaten werden sicher über Umgebungsvariablen geladen.

---

Built as part of the Udemy course *100 Days of Code: The Complete Python Pro Bootcamp*.
