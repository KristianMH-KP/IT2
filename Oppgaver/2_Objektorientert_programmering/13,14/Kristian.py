# Lag en klasse for billetter for vernepliktige som arver fra klassen Billett. 
# En vernepliktig får 90 % rabatt på en enkeltbillett. 
# Skriv ut resultatet fra beregnPris() og sjekk at prisen stemmer.

class Billett():
  def __init__(self):
      self.mva = 0.12
      self.pris = 20

  def beregnPris(self):
    return self.pris + (self.pris * self.mva)

class Barnebillett(Billett):
  def __init__(self):
      super().__init__()
      self.rabatt = 0.5
  
  def beregnPris(self):
      rabattpris = self.pris * self.rabatt
      return rabattpris + (rabattpris * self.mva)

class UkeBillett(Billett):
    def __init__(self):
        super().__init__()
        self.rabatt = 0.2
        self.antallEnkeltbilletter = 7

    def beregnPris(self):
        return super().beregnPris() * self.antallEnkeltbilletter * (1 - self.rabatt)
  
class Verneplikt(Billett):
    """ En klasse for å kunne beregne rabatten til vernepliktige """
    def __init__(self):
        super().__init__()
        self.Vernepliktrabatt = 0.1 #Hvis 1 er 100%, vil dette si at 1 - 0.9 = 0.1 så når vi ganger inn med 0.1 har vi fått 90% av
        
    def beregnPris(self):
        vernepliktpris = self.pris * self.vernepliktrabatt
        return vernepliktpris + (vernepliktpris * self.mva)
    
class Verneplikt(Billett):
    """En klasse for å beregne prisen for vernepliktige (90 % rabatt)"""
    def __init__(self):
        super().__init__()
        self.vernepliktandel = 0.1  # Betaler 10 % av prisen, altså 90 % rabatt

    def beregnPris(self):
        vernepliktpris = self.pris * self.vernepliktandel
        return vernepliktpris + (vernepliktpris * self.mva)

vanlig = Billett()
vernepliktig = Verneplikt()
barnebillet = Barnebillett()
ukebillett = UkeBillett()

print("Vanlig billett:", round(vanlig.beregnPris(), 2))
print("Vernepliktig billett:", round(vernepliktig.beregnPris(), 2))
print("Barnebilletet koster", round(barnebillet.beregnPris(),2))
print("Ukebilletten koster:", round(ukebillett.beregnPris(), 2))
