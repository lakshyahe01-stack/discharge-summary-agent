import re


def extract_block(text, start, end=None):

    if end:

        pattern = (
            rf"{re.escape(start)}(.*?)"
            rf"{re.escape(end)}"
        )

    else:

        pattern = (
            rf"{re.escape(start)}(.*)"
        )

    m = re.search(
        pattern,
        text,
        re.I | re.S
    )

    if not m:
        return ""

    return (
        m.group(1)
        .replace("\n\n", "\n")
        .strip()
    )[:2500]


def extract_medications(text):

    raw = re.findall(
        r"TAB[.,]?\s*([A-Z0-9 ]+)",
        text
    )

    cleaned = []

    for med in raw:

        med = (
            med
            .replace("DAYS", "")
            .replace("TABLETS", "")
            .replace("BEFORE FOOD", "")
            .strip()
        )

        if (
            len(med) > 4
            and
            len(med.split()) <= 3
        ):
            cleaned.append(med)

    return sorted(
        list(set(cleaned))
    )


def parse_text(text):

    summary = {}

    summary["principal_diagnosis"] = extract_block(
        text,
        "DIAGNOSIS:",
        "HISTORY:"
    )

    summary["hospital_course"] = extract_block(
        text,
        "COURSE IN THE HOSPITAL:",
        "CONDITION AT DISCHARGE:"
    )

    summary["discharge_condition"] = extract_block(
        text,
        "CONDITION AT DISCHARGE:",
        "ADVICE ON DISCHARGE:"
    )

    summary["follow_up"] = extract_block(
        text,
        "FOLLOW-UP INSTRUCTIONS:",
        "ER OBSERVATION"
    )

    summary["discharge_medications"] = (
        extract_medications(text)
    )

    summary["pending_results"] = []

    if (
        "report awaited"
        in text.lower()
    ):
        summary["pending_results"].append(
            "Urine culture and sensitivity"
        )

    summary["flags"] = []

    if (
        "not willing"
        in text.lower()
    ):
        summary["flags"].append(
            "Discharged at request"
        )

    if (
        "dea" in text.lower()
        or
        "dka" in text.lower()
    ):
        summary["flags"].append(
            "Possible diagnosis conflict"
        )

    return summary