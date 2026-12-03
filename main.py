"""Amazon Price Tracker

Scrapes the current price of a product on Amazon and sends an e-mail alert
when the price drops below a target value.
"""
import os
import smtplib

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

# --- Configuration (set these in a .env file, see .env.example) ---
SMTP_ADDRESS = os.environ.get("SMTP_ADDRESS", "smtp.gmail.com")
EMAIL_ADDRESS = os.environ["EMAIL_ADDRESS"]
EMAIL_PASSWORD = os.environ["EMAIL_PASSWORD"]  # use an app password, never your real password

PRODUCT_URL = os.environ.get(
    "PRODUCT_URL",
    "https://www.amazon.com/dp/B0CKY4YKNY",
)
TARGET_PRICE = float(os.environ.get("TARGET_PRICE", 299))

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Accept-Language": "de-DE,de;q=0.9,en-US;q=0.8,en;q=0.7",
}

# --- Scrape the product page ---
response = requests.get(PRODUCT_URL, headers=HEADERS)
soup = BeautifulSoup(response.content, "lxml")

price = soup.find(class_="a-offscreen").get_text()
title = soup.find(id="productTitle").get_text().strip()

price_as_float = float(price.split("$")[1])
print(f"{title}: {price_as_float}")

# --- Send an alert if the price is low enough ---
if price_as_float <= TARGET_PRICE:
    with smtplib.SMTP(SMTP_ADDRESS, port=587) as connection:
        connection.starttls()
        connection.login(user=EMAIL_ADDRESS, password=EMAIL_PASSWORD)
        connection.sendmail(
            from_addr=EMAIL_ADDRESS,
            to_addrs=EMAIL_ADDRESS,
            msg=f"Subject:Amazon Price Alert!\n\n{title} is now {price}\n{PRODUCT_URL}".encode("utf-8"),
        )
    print("Price alert sent.")
