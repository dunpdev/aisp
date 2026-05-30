
class NeusmereniGraf:
    def __init__(self):
        self.susedi = {}

    def dodaj_cvor(self, cvor):
        if cvor not in self.susedi:
            self.susedi[cvor] = []

    def dodaj_granu(self, cvor1, cvor2):
        self.dodaj_cvor(cvor1)
        self.dodaj_cvor(cvor2)
        self.susedi[cvor1].append(cvor2)
        self.susedi[cvor2].append(cvor1)

    def dohvati_susede(self, cvor):
        return self.susedi.get(cvor, [])
    
    # stampanje grafa
    def __str__(self):
        rezultat = ""
        for cvor, susedi in self.susedi.items():
            rezultat += f"{cvor}: {susedi}\n"
        return rezultat

graf = NeusmereniGraf()
graf.dodaj_granu('A', 'B')
graf.dodaj_granu('A', 'C')
graf.dodaj_granu('B', 'C')
graf.dodaj_granu('B', 'D')
graf.dodaj_granu('C', 'D')
print(graf)