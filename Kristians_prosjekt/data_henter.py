# data_henter.py – henter land fra API-et og lagrer dem lokalt

import json
from pathlib import Path

import requests

from modeller import Land

DATAMAPPE = Path(__file__).parent / "data"
LANDFIL = DATAMAPPE / "land.json"
API_URL = "https://restcountries.com/v3.1/all?fields=name,capital,flags"


def last_land():
    """Leser land fra data/land.json, eller henter fra API-et første gang."""
    if LANDFIL.exists():
        with open(LANDFIL, encoding="utf-8") as f:
            data = json.load(f)
    else:
        print("Henter land fra API-et ...")
        svar = requests.get(API_URL, timeout=15)
        svar.raise_for_status()
        data = svar.json()
        DATAMAPPE.mkdir(exist_ok=True)
        with open(LANDFIL, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)

    alle = [Land.fra_api(d) for d in data]
    return [land for land in alle if land.hovedstad != "Ukjent"]
