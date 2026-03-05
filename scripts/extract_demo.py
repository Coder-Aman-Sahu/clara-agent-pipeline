import sys
import os
from utils import *

def simple_extract(text):

    memo = {
        "company_name": "unknown",
        "business_hours": None,
        "services_supported": [],
        "emergency_definition": [],
        "questions_or_unknowns": []
    }

    lines = text.lower()

    if "fire" in lines:
        memo["services_supported"].append("fire protection")

    if "sprinkler" in lines:
        memo["services_supported"].append("sprinkler repair")

    if "alarm" in lines:
        memo["services_supported"].append("fire alarm")

    if "8" in lines and "5" in lines:
        memo["business_hours"] = {
            "days": "mon-fri",
            "start": "08:00",
            "end": "17:00",
            "timezone": "unknown"
        }

    if "emergency" in lines:
        memo["emergency_definition"].append("customer states emergency")

    memo["company_name"] = "demo_company"

    return memo


def main():

    transcript_path = sys.argv[1]

    with open(transcript_path) as f:
        text = f.read()

    memo = simple_extract(text)

    account_id = generate_account_id(memo["company_name"])

    base_path = f"outputs/accounts/{account_id}/v1"

    ensure_dir(base_path)

    memo["account_id"] = account_id

    save_json(memo, f"{base_path}/memo.json")

    print("Demo memo generated:", base_path)


if __name__ == "__main__":
    main()