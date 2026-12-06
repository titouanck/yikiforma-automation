from os import getenv

from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

from auth.login import login
from courses.list_courses import list_courses

load_dotenv()
YIKIFORMA_USERNAME = getenv("YIKIFORMA_USERNAME")
YIKIFORMA_PASSWORD = getenv("YIKIFORMA_PASSWORD")

def main():
    if not YIKIFORMA_USERNAME:
        print("YIKIFORMA_USERNAME is missing. Set it in .env")
        return 1
    if not YIKIFORMA_PASSWORD:
        print("YIKIFORMA_PASSWORD is missing. Set it in .env")
        return 1
    
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        if not login(page, YIKIFORMA_USERNAME, YIKIFORMA_PASSWORD):
            return 1
        list_courses(page)
        input("Appuie sur entrée pour fermer Chromium.")

if __name__ == "__main__":
    raise SystemExit(main())