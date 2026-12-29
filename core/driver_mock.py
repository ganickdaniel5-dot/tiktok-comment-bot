import time
import random

class MockDriver:
    def __init__(self, account_id: str, logger):
        self.account_id = account_id
        self.logger = logger

    def watch_and_scroll(self):
        watch_time = random.randint(2, 4)
        self.logger.info(f"[{self.account_id}] (Mock) Schaue Video für {watch_time}s...")
        time.sleep(watch_time)

    def post_comment(self, text: str) -> bool:
        self.logger.info(f"[{self.account_id}] (Mock) Poste Kommentar: '{text}'")
        return True
