# 📜 CNR Case Details Fetcher (Python + BeautifulSoup)

This project allows users to enter a **CNR Number** (Case Number Record) and fetch case details from the Indian eCourts website using **BeautifulSoup** for web scraping. The extracted information is then displayed and saved as a JSON file (`case_result.json`).

---

## ✅ Features

✔️ User inputs a **CNR number**  
✔️ Scrapes case details using **BeautifulSoup**  
✔️ Displays extracted details in the console  
✔️ Saves results to a JSON file  
✔️ Handles errors gracefully (e.g., invalid CNR or missing data)

---

## 📦 Requirements

Make sure Python is installed. Then, install the necessary libraries:

```bash
pip install requests beautifulsoup4

▶️ How to Run

# Clone the repository
git clone https://github.com/Fatimibee/cnr_case

# Navigate into the project folder
cd cnr-case-fetcher

Run the script:

python -u "main_file.py"


Enter a CNR number when prompted, e.g.:

MHXX010012342021


Output example:

📄 --- Case Information ---
case_number: None
listing_date: None
court_name: None
serial_number: None
status: Not listed today or tomorrow
✅ Saved results to case_result.json

📁 Output File

The scraper saves the scraped result to:

📂 case_result.json


Example:

{
  "case_number": null,
  "listing_date": null,
  "court_name": null,
  "serial_number": null,
  "status": "Not listed today or tomorrow"
}

⚠️ Important Notes

🔹 If the case is not listed today or tomorrow, some fields may return None.
🔹 Website structure may change, requiring code adjustments.
🔹 Use only valid CNR numbers (e.g. MHXX010012342021).

📌 Future Improvements (Optional Ideas)

✅ Add Streamlit UI
✅ Show loading spinner
✅ Add validation for incorrect CNR
✅ Display output in a table format