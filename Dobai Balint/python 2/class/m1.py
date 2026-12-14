forras = open('Dobai Balint\\python 2\\class\\M1.txt',  mode='r', encoding='utf-8')

class Autopalya:
    rendszam : str
    bejarat : int
    be_idopont : str
    kijarat : int
    ki_idopont : str
    def __init__(self,sor):
        adat = sor.strip().split()
        self.rendszam = str(adat[0])
        self.bejarat = int(adat[1])
        self.be_idopont = str(adat[2])
        self.kijarat = None
        self.ki_idopont = None

    def kihajtas(self,sor):
        adat = sor.strip().split()
        self.kijarat = int(adat[0])
        self.ki_idopont = str(adat[1])
    

    def __repr__(self):
        return f'{self.rendszam} be: {self.bejarat}/{self.be_idopont} ki: {self.kijarat}/{self.ki_idopont}'

autok = {}
for sor in forras:
    adat = sor.strip().split()
    rendszam = str(adat[0])
    if rendszam in autok:
        autok[rendszam].kihajtas(sor)
    else:
        autok[rendszam] = Autopalya(sor)



print('Vége.')


