# TikTok GoLogin Comment Bot

Dieses Repository laeuft komplett lokal auf deinem Rechner und verbindet sich ueber deinen eigenen GoLogin-Zugang mit TikTok.

## Schnellstart (Terminal-Kommandos)

### macOS
    git clone https://github.com/ganickdaniel5-dot/tiktok-comment-bot.git
    cd tiktok-comment-bot
    chmod +x setup_mac.command
    ./setup_mac.command
    source venv/bin/activate
    python3 main.py

### Windows (CMD)
    git clone https://github.com/ganickdaniel5-dot/tiktok-comment-bot.git
    cd tiktok-comment-bot
    setup_win.bat
    venv\Scripts\activate.bat
    python main.py

## Einrichtung
1. Repository klonen oder als ZIP entpacken.
2. Setup-Skript ausfuehren (erstellt .env und config/accounts.json).
3. In .env deinen eigenen GOLOGIN_API_TOKEN eintragen.
4. In config/accounts.json deine gologin_profile_id, Limits und Kommentar-Vorlagen anpassen.
5. Fuer den ersten Test DRIVER_MODE=mock lassen und python3 main.py (Windows: python main.py) starten.
6. Stoppen mit Ctrl + C.

## Hinweise
- Teile .env, config/accounts.json und data/state.json niemals mit Dritten.
- Zu schnelle Kommentare oder identische Texte erhoehen das Risiko fuer Captchas oder Sperren.
