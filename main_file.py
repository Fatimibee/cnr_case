import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import json

BASE_URL = "https://services.ecourts.gov.in/ecourtindia_v6/"

def get_case_details_by_cnr(cnr_number: str):
    session = requests.Session()

    # Step 1: Load initial page (sets session cookies)
    initial_url = BASE_URL + "?p=casestatus/index"
    session.get(initial_url)

    # Step 2: Submit CNR search request
    payload = {'cnr': cnr_number}
    response = session.post(BASE_URL + "?p=casestatus/cnr_status", data=payload)

    if response.status_code != 200:
        print("Failed to retrieve data.")
        return None

    return BeautifulSoup(response.text, 'lxml')


def parse_case_info(soup):
    """Extract listing date, court name, serial number from parsed HTML."""
    info = {
        "case_number": None,
        "listing_date": None,
        "court_name": None,
        "serial_number": None,
        "status": "Not listed today or tomorrow"
    }

    # Get case number
    case_no_tag = soup.find("div", string=lambda x: x and "Case Details" in x)
    if case_no_tag:
        info["case_number"] = case_no_tag.find_next("div").get_text(strip=True)

    # Find listing date
    listing_label = soup.find("td", string=lambda x: x and "Next Hearing Date" in x)
    if listing_label:
        listing_date = listing_label.find_next("td").get_text(strip=True)
        info["listing_date"] = listing_date

    # Find court name
    court_label = soup.find("td", string=lambda x: x and "Court Name" in x)
    if court_label:
        info["court_name"] = court_label.find_next("td").get_text(strip=True)

    # Find serial number (if any)
    serial_label = soup.find("td", string=lambda x: x and "Serial Number" in x)
    if serial_label:
        info["serial_number"] = serial_label.find_next("td").get_text(strip=True)

    return info


def check_listing(info):
    """Check if listing is today or tomorrow."""
    if not info["listing_date"]:
        return info

    today = datetime.today().date()
    tomorrow = today + timedelta(days=1)

    try:
        listing_dt = datetime.strptime(info["listing_date"], "%d-%m-%Y").date()
        if listing_dt == today:
            info["status"] = "Listed Today"
        elif listing_dt == tomorrow:
            info["status"] = "Listed Tomorrow"
        else:
            info["status"] = "Not listed today or tomorrow"
    except:
        info["status"] = "Invalid date format"

    return info


def save_to_json(info, filename="case_result.json"):
    with open(filename, "w") as f:
        json.dump(info, f, indent=4)
    print(f"✅ Saved results to {filename}")


if __name__ == "__main__":
    cnr = input("👉 Enter CNR Number: ").strip()
    print(f"\n🔍 Fetching details for CNR: {cnr} ...")

    soup = get_case_details_by_cnr(cnr)
    if not soup:
        print("❌ Error fetching data.")
        exit(1)

    info = parse_case_info(soup)
    info = check_listing(info)

    print("\n📄 --- Case Information ---")
    for k, v in info.items():
        print(f"{k}: {v}")

    save_to_json(info)
