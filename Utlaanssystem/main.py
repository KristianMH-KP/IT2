class utstyr:
    def __init__ (self, navn, utstyr_id, utlaant=False):
        self.navn = navn
        self.utstyr_id = utstyr_id
        self.utlaant = utlaant
        
        def laane_ut():
            pass
        
        def levere_tilbake():
            pass
        
        vis_info(self):
            status = "Utlånt" if self.utlaant else "Tilgjenglig"
            print(f{self.navn} med id "self.utstyr_id}" er {status})