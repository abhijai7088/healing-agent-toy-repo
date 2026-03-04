# Healing Agent Toy Repo (Python)

This repo is intentionally written with a few small bugs so an automated CI/CD healing agent can:
- run tests
- detect failures
- patch minimal fixes
- commit changes
- re-run and pass

## Run locally
pip install -r requirements.txt
pytest -q
