import sys
from utils import *

def parse_onboarding(text):

    updates = {}

    if "service trade" in text.lower():
        updates["integration_constraints"] = [
            "never create sprinkler jobs in ServiceTrade"
        ]

    if "dispatch" in text.lower():
        updates["emergency_routing_rules"] = [
            "route emergency calls to dispatch"
        ]

    return updates


def main():

    onboarding_file = sys.argv[1]
    memo_v1 = sys.argv[2]

    with open(onboarding_file) as f:
        text = f.read()

    v1 = load_json(memo_v1)

    updates = parse_onboarding(text)

    v2 = v1.copy()
    v2.update(updates)

    account_id = v1["account_id"]

    base_path = f"outputs/accounts/{account_id}/v2"

    ensure_dir(base_path)

    save_json(v2, f"{base_path}/memo.json")

    log = create_changelog(v1, v2)

    with open(f"outputs/accounts/{account_id}/changelog.md", "w") as f:
        f.write(log)

    print("Onboarding updates applied.")


if __name__ == "__main__":
    main()