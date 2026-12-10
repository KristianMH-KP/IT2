class Rektangel:

    def __init__(self, lengde, bredde):
        self.lengde = lengde
        self.bredde = bredde

    def areal(self):
        return self.lengde * self.bredde

    def visInfo(self):
        print(f" lengden til rektangelet er {self.lengde}, og bredden er {self.bredde}")


class Kvadrat(Rektangel):

    def __init__(self, sidekant):
        super().__init__(sidekant, sidekant)

k1 = Rektangel(1,2)
print(k1.areal())
k1.visInfo()
