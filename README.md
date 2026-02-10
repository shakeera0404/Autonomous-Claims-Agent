# Autonomous Claims Agent

## Overview
This project implements a lightweight agent that processes
First Notice of Loss (FNOL) documents in PDF format.
The agent extracts key claim fields, validates mandatory data,
classifies the claim, and routes it to the appropriate workflow.

## Features
- PDF text extraction from FNOL documents
- Best-effort key field extraction
- Missing and inconsistent field detection
- Rule-based claim classification
- Claim routing with explanation
- JSON output for downstream processing

## Technologies Used
- Python 3.9+
- pdfplumber
- Standard Python libraries (re, json)

## Project Structure
Autonomous-Claims-Agent/
├── input/
│ └── acord_fnol.pdf
├── src/
│ ├── extractor.py
│ ├── validator.py
│ ├── router.py
│ └── main.py
├── output/
│ └── result.json
├── requirements.txt
└── README.md


## How to Run
1. Create and activate a virtual environment
2. Install dependencies:
    pip install -r requirements.txt
3. Run the agent:
    python src/main.py


## Routing Logic
- If mandatory FNOL fields are missing or unclear, the claim is routed to `MANUAL_REVIEW`
- If bodily injury is detected, the claim is routed to `INJURY_CLAIMS`
- Otherwise, the claim is routed to `AUTO_CLAIMS`




