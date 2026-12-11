# modeller.py – dataklassene i spillet

from io import BytesIO

import pygame
import requests


class Land:
    """Ett land med data vi kan lage spørsmål fra."""

    def __init__(self, navn, hovedstad, flagg_url):
        self.navn = navn
        self.hovedstad = hovedstad
        self.flagg_url = flagg_url
        self._flagg = None

    def __str__(self):
        return f"{self.navn} ({self.hovedstad})"

    def hent_flagg(self, bredde=300):
        """Laster ned flagget som et pygame-bilde (bare første gang)."""
        if self._flagg is None:
            svar = requests.get(self.flagg_url, timeout=10)
            svar.raise_for_status()
            bilde = pygame.image.load(BytesIO(svar.content), "flagg.png")
            hoyde = int(bilde.get_height() * bredde / bilde.get_width())
            self._flagg = pygame.transform.smoothscale(bilde, (bredde, hoyde))
        return self._flagg

    @classmethod
    def fra_api(cls, data):
        """Lager et Land fra én ordbok fra REST Countries-API-et."""
        return cls(
            navn=data["name"]["common"],
            hovedstad=data["capital"][0] if data.get("capital") else "Ukjent",
            flagg_url=data["flags"]["png"],
        )


class Sporsmal:
    """Ett quizspørsmål med fire alternativer."""

    def __init__(self, tekst, alternativer, riktig, land=None):
        self.tekst = tekst
        self.alternativer = alternativer
        self.riktig = riktig
        self.land = land   # satt bare for flaggspørsmål

    def sjekk(self, svar):
        return svar == self.riktig
