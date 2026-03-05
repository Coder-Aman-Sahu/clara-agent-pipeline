import sys
from utils import *

def generate_agent(memo):

    agent = {
        "agent_name": memo["company_name"] + " Voice Agent",
        "version": "v1",
        "voice_style": "professional",
        "key_variables": {
            "business_hours": memo.get("business_hours"),
            "services": memo.get("services_supported")
        },
        "system_prompt": build_prompt(memo)
    }

    return agent


def build_prompt(memo):

    prompt = f"""
You are a voice assistant for {memo['company_name']}.

Business hours flow:
- greet caller
- ask reason for call
- collect name and phone number
- route call to appropriate department
- if transfer fails apologize and log callback

After hours flow:
- greet caller
- ask if emergency
- if emergency collect name, phone, address
- attempt transfer to emergency dispatch
- if transfer fails assure follow up

Always ask if caller needs anything else before closing.
"""

    return prompt


def main():

    memo_path = sys.argv[1]

    memo = load_json(memo_path)

    agent = generate_agent(memo)

    output_path = memo_path.replace("memo.json", "agent_spec.json")

    save_json(agent, output_path)

    print("Agent spec created:", output_path)


if __name__ == "__main__":
    main()