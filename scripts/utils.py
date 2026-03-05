import json
import os
from datetime import datetime

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)

def save_json(data, path):
    with open(path, "w") as f:
        json.dump(data, f, indent=4)

def load_json(path):
    with open(path) as f:
        return json.load(f)

def generate_account_id(company_name):
    return company_name.lower().replace(" ", "_")

def create_changelog(old_data, new_data):
    changes = []

    for key in new_data:
        if key not in old_data:
            changes.append(f"Added field: {key}")
        elif old_data[key] != new_data[key]:
            changes.append(f"Updated {key}")

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    log = f"Change log generated {timestamp}\n\n"
    for c in changes:
        log += f"- {c}\n"

    return log