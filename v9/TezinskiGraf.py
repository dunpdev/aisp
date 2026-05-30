
class TezinskiGraf:
    def __init__(self):
        self.susedi = {}

    def dodaj_cvor(self, cvor):
        if cvor not in self.susedi:
            self.susedi[cvor] = []

    def dodaj_granu(self, cvor1, cvor2, tezina):
        self.dodaj_cvor(cvor1)
        self.dodaj_cvor(cvor2)
        self.susedi[cvor1].append((cvor2, tezina))
        self.susedi[cvor2].append((cvor1, tezina))

    def dohvati_susede(self, cvor):
        return self.susedi.get(cvor, [])
    
    def dohvati_tezinus(self, cvor1, cvor2):
        for sused, tezina in self.susedi.get(cvor1, []):
            if sused == cvor2:
                return tezina
        return None  # Ako nema grane između cvorova

    # stampanje grafa
    def __str__(self):
        rezultat = ""
        for cvor, susedi in self.susedi.items():
            rezultat += f"{cvor}: {susedi}\n"
        return rezultat



graf = TezinskiGraf()
graf.dodaj_granu('A', 'B', 1)
graf.dodaj_granu('A', 'C', 4)
graf.dodaj_granu('B', 'C', 2)
graf.dodaj_granu('B', 'D', 5)
graf.dodaj_granu('C', 'D', 1)
print(graf)