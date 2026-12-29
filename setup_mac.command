#!/bin/bash
cd "$(dirname "$0")"
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
playwright install chromium
[ ! -f .env ] && cp .env.example .env
[ ! -f config/accounts.json ] && cp config/accounts.example.json config/accounts.json
echo "Setup fertig! Bitte .env und config/accounts.json ausfuellen."
