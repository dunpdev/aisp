from usmenieGraf import UsmereniGraf


class Warshal:
    def __init__(self, graf):
        self.graf = graf
        self.cvorovi = list(graf.susedi.keys())
        self.n = len(self.cvorovi)
        self.indeks_cvorova = {cvor: i for i, cvor in enumerate(self.cvorovi)}
        self.matrica_puta = [[0] * self.n for _ in range(self.n)]
        self.inicijalizuj_matricu_puta()

    def inicijalizuj_matricu_puta(self):
        for cvor, susedi in self.graf.susedi.items():
            i = self.indeks_cvorova[cvor]
            for sused in susedi:
                j = self.indeks_cvorova[sused]
                self.matrica_puta[i][j] = 1  # Postoji put između cvorova

    def warshalov_algoritam(self):
        for k in range(self.n):
            for i in range(self.n):
                for j in range(self.n):
                    if self.matrica_puta[i][j] == 0 and (self.matrica_puta[i][k] == 1 and self.matrica_puta[k][j] == 1):
                        self.matrica_puta[i][j] = 1

    def stampaj_matricu_puta(self):
        print("Matrica puta:")
        print("   " + " ".join(f"{cvor:>3}" for cvor in self.cvorovi))
        for i, cvor_i in enumerate(self.cvorovi):
            print(f"{cvor_i:>3} " + " ".join(f"{self.matrica_puta[i][j]:>3}" for j in range(self.n)))


from usmenieGraf import UsmereniGraf
graf = UsmereniGraf()
graf.dodaj_granu('A', 'B')
graf.dodaj_granu('A', 'C')
graf.dodaj_granu('C', 'D')
print(graf)
warshal = Warshal(graf)
warshal.warshalov_algoritam()
warshal.stampaj_matricu_puta()