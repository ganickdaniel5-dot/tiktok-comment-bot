import os
import random
import time
import requests
from playwright.sync_api import sync_playwright

class TikTokDriver:
    def __init__(self, account: dict, api_token: str, logger):
        self.account_id = account["account_id"]
        self.profile_id = account["gologin_profile_id"]
        self.api_token = api_token
        self.logger = logger
        self.local_api_url = os.getenv("GOLOGIN_LOCAL_API", "http://localhost:36912")
        self._playwright = None
        self._browser = None
        self._page = None

    def connect(self) -> bool:
        if not self.api_token or self.api_token == "HIER_DEIN_TOKEN_EINTRAGEN":
            self.logger.error(f"[{self.account_id}] GOLOGIN_API_TOKEN fehlt in .env.")
            return False
        if not self.profile_id or self.profile_id == "HIER_SPAETER_EINTRAGEN":
            self.logger.error(f"[{self.account_id}] gologin_profile_id fehlt in accounts.json.")
            return False

        try:
            resp = requests.post(
                f"{self.local_api_url}/browser/start-profile",
                json={"profileId": self.profile_id, "sync": True},
                headers={"Authorization": f"Bearer {self.api_token}"},
                timeout=30,
            )
            resp.raise_for_status()
            ws_endpoint = resp.json().get("wsUrl") or resp.json().get("wsEndpoint")
            if not ws_endpoint:
                self.logger.error(f"[{self.account_id}] Keine wsUrl/wsEndpoint von Gologin erhalten.")
                return False

            self._playwright = sync_playwright().start()
            self._browser = self._playwright.chromium.connect_over_cdp(ws_endpoint)
            context = self._browser.contexts[0] if self._browser.contexts else self._browser.new_context()
            self._page = context.pages[0] if context.pages else context.new_page()
            self._page.goto("https://www.tiktok.com/foryou", wait_until="domcontentloaded", timeout=30000)
            return True
        except Exception as exc:
            self.logger.error(f"[{self.account_id}] Gologin-Connect fehlgeschlagen: {exc}")
            self.close()
            return False

    def watch_and_scroll(self):
        watch_time = random.randint(6, 15)
        self.logger.info(f"[{self.account_id}] [TikTok] Profil {self.profile_id} – schaue Video für {watch_time}s...")
        if self._page:
            time.sleep(watch_time)
            self._page.keyboard.press("ArrowDown")
            time.sleep(random.uniform(1.5, 3.5))
        else:
            time.sleep(2)

    def post_comment(self, text: str) -> bool:
        if not self._page:
            self.logger.error(f"[{self.account_id}] Kein aktiver Browser-Tab für Kommentar vorhanden.")
            return False
        try:
            # Selektoren bei TikTok ggf. im Live-Test anpassen
            comment_box = self._page.locator('[contenteditable="true"]').first
            comment_box.click(timeout=10000)
            for ch in text:
                comment_box.type(ch, delay=random.randint(45, 130))
            self._page.keyboard.press("Enter")
            self.logger.info(f"[{self.account_id}] [TikTok] Kommentar abgeschickt: '{text}'")
            return True
        except Exception as exc:
            self.logger.error(f"[{self.account_id}] [TikTok] Kommentar fehlgeschlagen: {exc}")
            return False

    def close(self):
        try:
            if self._browser:
                self._browser.close()
        except Exception:
            pass
        try:
            if self._playwright:
                self._playwright.stop()
        except Exception:
            pass
        try:
            if self.api_token:
                requests.post(
                    f"{self.local_api_url}/browser/stop-profile",
                    json={"profileId": self.profile_id},
                    headers={"Authorization": f"Bearer {self.api_token}"},
                    timeout=10,
                )
        except Exception:
            pass
