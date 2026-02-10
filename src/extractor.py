import pdfplumber
import re

def extract_text(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


def extract_fields(text):
    data = {}

    def find(pattern):
        match = re.search(pattern, text, re.IGNORECASE)
        return match.group(1).strip() if match else None

    data["insured_name"] = find(r"NAME OF INSURED.*?\n(.*)")
    data["policy_number"] = find(r"POLICY NUMBER\s*([A-Z0-9-]+)")
    data["date_of_loss"] = find(r"DATE OF LOSS.*?(\d{2}/\d{2}/\d{4})")
    data["vehicle_make"] = find(r"MAKE:\s*([A-Z0-9 ]+)")
    data["vehicle_year"] = find(r"YEAR\s*([0-9]{4})")

    data["injury"] = True if "INJURED" in text.upper() else False

    return data
