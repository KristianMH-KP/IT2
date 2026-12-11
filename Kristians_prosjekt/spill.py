# spill.py – Spill-klassen og spill-løkka (beta)

import random

import pygame

from data_henter import last_land
from gui import BAKGRUNN, GRA, GRONN, GUL, HVIT, ROD, Knapp, tegn_tekst
from modeller import Sporsmal

BREDDE, HOYDE = 800, 600
ANTALL_SPORSMAL = 10


def lag_sporsmal(land_liste):
    """Lager et tilfeldig hovedstad- eller flaggspørsmål."""
    valgte = random.sample(land_liste, 4)
    fasit = valgte[0]

    if random.random() < 0.5:
        try:
            fasit.hent_flagg()
            alternativer = [land.navn for land in valgte]
            random.shuffle(alternativer)
            return Sporsmal("Hvilket land har dette flagget?",
                            alternativer, fasit.navn, land=fasit)
        except Exception as feil:
            print("Fikk ikke hentet flagget:", feil)

    alternativer = [land.hovedstad for land in valgte]
    random.shuffle(alternativer)
    return Sporsmal(f"Hva er hovedstaden i {fasit.navn}?",
                    alternativer, fasit.hovedstad)


class Spill:
    """Tilstander: "meny" -> "spill" -> "resultat" -> "meny" """

    def __init__(self):
        pygame.init()
        self.skjerm = pygame.display.set_mode((BREDDE, HOYDE))
        pygame.display.set_caption("Verdensreisen (beta)")
        self.klokke = pygame.time.Clock()
        self.font_stor = pygame.font.SysFont("arial", 44, bold=True)
        self.font = pygame.font.SysFont("arial", 24)

        self.land = last_land()
        self.tilstand = "meny"
        self.kjorer = True

        self.start_knapp = Knapp(BREDDE // 2 - 120, 280, 240, 60, "Start")
        self.meny_knapp = Knapp(BREDDE // 2 - 120, 400, 240, 60, "Til menyen")

        self.poeng = 0
        self.nummer = 0
        self.sporsmal = None
        self.svarknapper = []
        self.har_svart = False
        self.svar_tid = 0

    # ---------- spill-løkka ----------
    def kjor(self):
        while self.kjorer:
            self.handter_hendelser()
            self.oppdater()
            self.tegn()
            self.klokke.tick(60)
        pygame.quit()

    def handter_hendelser(self):
        for h in pygame.event.get():
            if h.type == pygame.QUIT:
                self.kjorer = False
            elif h.type == pygame.MOUSEBUTTONDOWN:
                if self.tilstand == "meny" and self.start_knapp.er_klikket(h.pos):
                    self.start_runde()
                elif self.tilstand == "spill" and not self.har_svart:
                    for knapp in self.svarknapper:
                        if knapp.er_klikket(h.pos):
                            self.svar(knapp)
                elif self.tilstand == "resultat" and self.meny_knapp.er_klikket(h.pos):
                    self.tilstand = "meny"

    # ---------- logikk ----------
    def start_runde(self):
        self.poeng = 0
        self.nummer = 0
        self.tilstand = "spill"
        self.neste_sporsmal()

    def neste_sporsmal(self):
        self.nummer += 1
        if self.nummer > ANTALL_SPORSMAL:
            self.tilstand = "resultat"
            return
        self.sporsmal = lag_sporsmal(self.land)
        self.har_svart = False
        self.svarknapper = []
        for i, alt in enumerate(self.sporsmal.alternativer):
            x = 60 + (i % 2) * 350
            y = 430 + (i // 2) * 75
            self.svarknapper.append(Knapp(x, y, 330, 60, alt))

    def svar(self, valgt):
        if self.sporsmal.sjekk(valgt.tekst):
            self.poeng += 1
        for knapp in self.svarknapper:
            if knapp.tekst == self.sporsmal.riktig:
                knapp.farge = GRONN
            elif knapp is valgt:
                knapp.farge = ROD
        self.har_svart = True
        self.svar_tid = pygame.time.get_ticks()

    def oppdater(self):
        # Vis fasit i ett sekund før neste spørsmål
        if self.tilstand == "spill" and self.har_svart:
            if pygame.time.get_ticks() - self.svar_tid > 1000:
                self.neste_sporsmal()

    # ---------- tegning ----------
    def tegn(self):
        self.skjerm.fill(BAKGRUNN)
        midt = BREDDE // 2

        if self.tilstand == "meny":
            tegn_tekst(self.skjerm, "Verdensreisen", self.font_stor, GUL, (midt, 150))
            tegn_tekst(self.skjerm, f"{len(self.land)} land lastet inn",
                       self.font, GRA, (midt, 210))
            self.start_knapp.tegn(self.skjerm, self.font)

        elif self.tilstand == "spill":
            tegn_tekst(self.skjerm, f"Spørsmål {self.nummer}/{ANTALL_SPORSMAL}   Poeng: {self.poeng}",
                       self.font, GRA, (midt, 30))
            tegn_tekst(self.skjerm, self.sporsmal.tekst, self.font, HVIT, (midt, 90))
            if self.sporsmal.land:
                flagg = self.sporsmal.land.hent_flagg()
                self.skjerm.blit(flagg, flagg.get_rect(center=(midt, 260)))
            for knapp in self.svarknapper:
                knapp.tegn(self.skjerm, self.font)

        elif self.tilstand == "resultat":
            tegn_tekst(self.skjerm, "Ferdig!", self.font_stor, GUL, (midt, 180))
            tegn_tekst(self.skjerm, f"Du fikk {self.poeng} av {ANTALL_SPORSMAL} riktige",
                       self.font, HVIT, (midt, 260))
            self.meny_knapp.tegn(self.skjerm, self.font)

        pygame.display.flip()
