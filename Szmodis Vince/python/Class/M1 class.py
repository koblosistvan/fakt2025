forras = open('Szmodis Vince\\python\\Class\\M1.txt', mode='r', encoding='utf-8')

class Ido: 
    ora: int
    perc: int
    mperc: int

    def __init__(self, ora, perc, mperc):
        self.ora = ora
        self.perc = perc
        self.mperc = mperc

    def masodpercben(self):
        return self.ora*3600 + self.perc*60 + self.mperc 
    
    def __gt__(self, other):
        return self.masodpercben() > other.masodpercben()

    def __sub__(self, other):
        return other.masodpercben() - self.masodpercben()

class Auto:
    rendszam: str
    bejarat: int
    kijarat: int
    belepes: Ido
    kilepes: Ido

    def __init__(self, sor):
        adat = sor.strip().split()
        self.rendszam = adat[0]
        self.bejarat = int(adat[1])
        self.belepes = adat[2]
        
        adat = self.belepes.strip().split(':')
        Ido(int(adat[0]), int(adat[1]), int(adat[2]))
    

    def kiment(self, sor):
        adat = sor.strip().split()
        self.kijarat = int(adat[1])
        adat = self.belepes.strip().split(':')
        Ido(int(adat[0]), int(adat[1]), int(adat[2]))

autok={}
for sor in forras:
    rendszam = sor.strip().split()[0]
    if rendszam in autok:
        autok[rendszam].kiment(sor)
    else:
        autok[rendszam] = Auto(sor)
