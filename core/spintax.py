import random
import re

def parse_spintax(text: str) -> str:
    pattern = re.compile(r"\{([^{}]+)\}")
    while True:
        match = pattern.search(text)
        if not match:
            break
        choices = match.group(1).split("|")
        text = text[:match.start()] + random.choice(choices) + text[match.end():]
    return text.strip()

def pick_comment(templates: list[str]) -> str:
    if not templates:
        return ""
    return parse_spintax(random.choice(templates))
