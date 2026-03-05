# Clara AI Automation Pipeline

This project implements a zero-cost automation pipeline that converts demo call transcripts into AI voice agent configurations and updates them during onboarding.

The system simulates Clara's onboarding automation workflow.

---

# Architecture

Demo Call Transcript
↓
Extract Structured Account Memo
↓
Generate Retell Agent Spec (v1)

Onboarding Transcript
↓
Apply Updates to Memo
↓
Generate Agent Spec (v2)
↓
Create Change Log

---

# Project Structure
clara-agent-pipeline/

inputs/
demo_calls/
onboarding_calls/

scripts/
extract_demo.py
generate_agent.py
apply_onboarding_update.py

outputs/
accounts/

workflows/
demo_pipeline.json
onboarding_pipeline.json


---

# Running the Pipeline

### Generate initial agent

python scripts/extract_demo.py inputs/demo_calls/demo1.txt
python scripts/generate_agent.py outputs/accounts/demo_company/v1/memo.json

### Apply onboarding updates

python scripts/apply_onboarding_update.py inputs/onboarding_calls/onboarding1.txt outputs/accounts/demo_company/v1/memo.json


---

# Output

Outputs are stored under:

outputs/accounts/<account_id>/

Including:
memo.json
agent_spec.json
changelog.md


---

# Automation Workflow

n8n workflows are provided in:



They demonstrate:

• Demo call → Agent creation  
• Onboarding call → Agent update  

---

# Design Principles

- Zero-cost tooling
- Versioned agent configurations
- Structured JSON outputs
- Reproducible automation workflow

---
