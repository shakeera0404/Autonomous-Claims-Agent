import json
from extractor import extract_text, extract_fields
from validator import validate_fields
from router import route_claim

PDF_PATH = "input/acord_fnol.pdf"
OUTPUT_PATH = "output/result.json"

def main():
    text = extract_text(PDF_PATH)
    extracted_data = extract_fields(text)
    validation_result = validate_fields(extracted_data)
    routing_result = route_claim(extracted_data, validation_result)

    final_output = {
        "extracted_data": extracted_data,
        "validation": validation_result,
        "routing": routing_result
    }

    with open(OUTPUT_PATH, "w") as f:
        json.dump(final_output, f, indent=4)

    print("Claim processed successfully")
    print(json.dumps(final_output, indent=4))


if __name__ == "__main__":
    main()
