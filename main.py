import json

from app.extraction.pdf_reader import read_pdf
from app.extraction.parser import parse_text


PDF = "patients/patient 2.pdf"

text = read_pdf(PDF)

summary = parse_text(text)

trace = [
    {
        "step": 1,
        "action": "OCR extraction",
        "status": "success"
    },
    {
        "step": 2,
        "action": "Clinical parsing",
        "status": "success"
    },
    {
        "step": 3,
        "action": "Conflict review",
        "status": (
            "flagged"
            if summary["flags"]
            else "clear"
        )
    }
]

with open(
    "output/patient_2_summary.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        summary,
        f,
        indent=2,
        ensure_ascii=False
    )

with open(
    "output/patient_2_trace.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        trace,
        f,
        indent=2
    )

print("\nGenerated summary + trace")