# gui.py – knapper og farger

import pygame

BAKGRUNN = (24, 32, 52)
HVIT = (245, 245, 245)
GRA = (150, 160, 180)
GUL = (240, 190, 60)
GRONN = (46, 160, 90)
ROD = (200, 60, 60)
KNAPP_FARGE = (52, 72, 110)
KNAPP_HOVER = (72, 100, 150)


class Knapp:
    """En klikkbar knapp med tekst."""

    def __init__(self, x, y, bredde, hoyde, tekst):
        self.rect = pygame.Rect(x, y, bredde, hoyde)
        self.tekst = tekst
        self.farge = None   # brukes til å vise grønn/rød fasit

    def tegn(self, skjerm, font):
        if self.farge:
            farge = self.farge
        elif self.rect.collidepoint(pygame.mouse.get_pos()):
            farge = KNAPP_HOVER
        else:
            farge = KNAPP_FARGE
        pygame.draw.rect(skjerm, farge, self.rect, border_radius=10)
        bilde = font.render(self.tekst, True, HVIT)
        skjerm.blit(bilde, bilde.get_rect(center=self.rect.center))

    def er_klikket(self, pos):
        return self.rect.collidepoint(pos)


def tegn_tekst(skjerm, tekst, font, farge, sentrum):
    """Tegner tekst sentrert rundt et punkt."""
    bilde = font.render(tekst, True, farge)
    skjerm.blit(bilde, bilde.get_rect(center=sentrum))
