from pathlib import Path
import re
import json

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from config import BASE_URL
from playwright_helpers import appears_within
from courses.ifsi_2025_2028_2e_annee.course import COURSE_PATH, EDT_TAB_LABEL

EDT_SUBDIR = "data/"

def get_edt_links(page):
    page.goto(f"{BASE_URL}{COURSE_PATH}")

    edt_tab = page.locator(f".nav-link[title={EDT_TAB_LABEL}]")

    try:
        edt_tab.click()
    except PlaywrightTimeoutError:
        return False

    edt_urls_by_label = {}
    links = page.locator("a.courseindex-link").filter(has_text="EDT")
    if appears_within(links, 5000):
        for link in links.all():
            href = link.get_attribute("href")
            if href and "/mod/resource/" in href:
                edt_urls_by_label[link.inner_text()] = link.get_attribute("href")
    return edt_urls_by_label

def download_edt(page, label, url):
    response = page.request.get(url)

    if response.ok and response.headers.get("content-type", "").startswith("application/pdf"):
        try:
            edt_dir_name = label.rstrip()
            match = re.search(r"[vV]([0-9]+)$", edt_dir_name)
            if match:
                edt_dir_name = edt_dir_name.removesuffix(match.group(0)).rstrip()
                version = int(match.group(1))
            else:
                version = None

            edt_dir_path = Path(__file__).resolve().parent / EDT_SUBDIR / edt_dir_name            
            states_path = edt_dir_path / "states/"
            states_path.mkdir(parents=True, exist_ok=True)

            state_number = 0
            states = sorted(states_path.glob("*.json"))
            if states:
                state_number = int(states[-1].name.removesuffix(".json")) + 1

            state_content = {}
            state_content["version"] = version

            pdf_path = edt_dir_path / "latest.pdf"
            pdf_path.write_bytes(response.body())

            state_file_path = states_path / f"{state_number:03d}.json"
            
            with state_file_path.open("x", encoding="utf-8") as state_file:
                json.dump(state_content, state_file, indent=4)
            

            return True
        except OSError as error:
            print(f"Impossible d'enregistrer le PDF : {error}")
    return False

def download_all_edt(page):
    edt_links = get_edt_links(page)
    if not edt_links:
        return False
    for label, url in edt_links.items():
        # print(f"{label}: {url}")
        if not download_edt(page, label, url):
            return False
    return True
    
