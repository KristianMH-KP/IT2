class Utstyr:
    def __init__ (self, navn, utstyr_id, utlaant=False):
        self.navn = navn
        self.utstyr_id = utstyr_id
        self.utlaant = utlaant
        
    def laane_ut(self):
            pass
        
    def levere_tilbake(self):
            pass
        
    def vis_info(self):
            status = "Utlaant" if self.utlaant else "Tilgjenglig"
            print(f"{self.navn} med id {self.utstyr_id} er {status}")
            
#testing
Robot = Utstyr("Marvin", 42)
Robot.vis_info()