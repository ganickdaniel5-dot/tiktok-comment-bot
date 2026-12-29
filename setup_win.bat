@echo off
python -m venv venv
call venv\Scripts\activate.bat
pip install -r requirements.txt
playwright install chromium
if not exist .env copy .env.example .env
if not exist config\accounts.json copy config\accounts.example.json config\accounts.json
echo Setup fertig! Bitte .env und config\accounts.json ausfuellen.
pause
