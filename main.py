import json
import os
import random
import time
from datetime import datetime
from pathlib import Path

from core.logger import setup_logger
from core.spintax import pick_comment
from core.limits import get_today_count, increment_count
from core.driver_mock import MockDriver
from core.driver_tiktok import TikTokDriver
from core.driver_linkedin import LinkedInDriver

CONFIG_PATH = Path("config/accounts.json")
ENV_PATH = Path(".env")
IDLE_SLEEP_SECONDS = 300

def load_env_file() -> None:
    if not ENV_PATH.exists():
        return
    for line in ENV_PATH.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        os.environ.setdefault(key.strip(), val.strip().strip('"').strip("'"))

def is_within_hours(start_h: int, end_h: int, now_hour: int) -> bool:
    if start_h == end_h:
        return True
    if start_h < end_h:
        return start_h <= now_hour < end_h
    return now_hour >= start_h or now_hour < end_h

def build_driver(acc: dict, driver_mode: str, api_token: str, logger):
    acc_id = acc["account_id"]
    platform = acc.get("platform", "tiktok").lower()
    if driver_mode != "gologin":
        return MockDriver(acc_id, logger)
    if platform == "linkedin":
        return LinkedInDriver(acc, api_token, logger)
    return TikTokDriver(acc, api_token, logger)

def run_loop():
    load_env_file()
    logger = setup_logger()
    driver_mode = os.getenv("DRIVER_MODE", "mock").lower()
    api_token = os.getenv("GOLOGIN_API_TOKEN", "")
    test_mode = driver_mode != "gologin"

    logger.info(f"Starte Multi-Plattform-Loop. DRIVER_MODE={driver_mode} (Stoppen mit Ctrl+C)")

    try:
        while True:
            accounts = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
            did_work = False
            now_hour = datetime.now().hour

            for acc in accounts:
                acc_id = acc["account_id"]
                start_h = acc["active_hours"]["start"]
                end_h = acc["active_hours"]["end"]

                if not test_mode and not is_within_hours(start_h, end_h, now_hour):
                    continue

                used = get_today_count(acc_id)
                limit = acc["daily_limit"]
                if used >= limit:
                    continue

                did_work = True
                driver = build_driver(acc, driver_mode, api_token, logger)
                driver.watch_and_scroll()

                comment = pick_comment(acc["comment_templates"])
                if driver.post_comment(comment):
                    new_count = increment_count(acc_id)
                    logger.info(f"[{acc_id}] Gespeichert: {new_count}/{limit} Kommentare heute.")

                wait_s = random.randint(3, 5) if test_mode else random.randint(
                    acc["delay_seconds"]["min"], acc["delay_seconds"]["max"]
                )
                logger.info(f"[{acc_id}] Warte {wait_s}s...")
                time.sleep(wait_s)

            if not did_work:
                logger.info(f"Keine aktiven Accounts verfügbar. Schlafe {IDLE_SLEEP_SECONDS}s...")
                time.sleep(IDLE_SLEEP_SECONDS)

    except KeyboardInterrupt:
        logger.info("Bot durch Benutzer (Ctrl+C) sauber beendet.")

if __name__ == "__main__":
    run_loop()
