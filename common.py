"""Refresh the marked sections of the two profile pages. Python 3.10+."""
import html
import json
import os
import re
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

OWNER = "luisllamasbinaburo"
GH = "https://github.com/" + OWNER + "/"
SITE = "https://www.luisllamas.es"
CHANNEL = "UChZqffTejJZRopS6ZBtqzeg"
INDEXES = {OWNER, "awesome-esp32-projects", "arduino-libraries", "maker-projects", "developer-tools"}


def fetch(url):
    headers = {"User-Agent": "LuisLlamas-Profile/1.0"}
    if url.startswith("https://api.github.com/") and os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=20) as response:
        return response.read().decode("utf-8")


def repositories():
    result = {}
    for page in range(1, 101):
        batch = json.loads(fetch(f"https://api.github.com/users/{OWNER}/repos?type=owner&per_page=100&page={page}"))
        for r in batch:
            if not (r["fork"] or r["archived"] or r["private"] or r["name"] in INDEXES):
                result[r["name"]] = r
        if len(batch) < 100:
            break
    if "ESP32-PixelCity" not in result or "Arduino-List" not in result:
        raise ValueError("Incomplete repository list")
    return result


def clean(text):
    return html.escape(" ".join(text.split())).replace("|", "&#124;").replace("[", "&#91;").replace("]", "&#93;")


