forras = open(r"Ódor Artúr\python\class\M1.txt", mode="r", encoding="utf8")

class Ido:
    def __init__(self):
        pass

class Autok:
    rendsz: str
    behajto: int
    lehajto: int
    ido_be: Ido
    ido_ki: Ido

    def __init__(self, sor):
        adat = sor.strip().split()
        self.rendsz = adat[0]
        self.behajto = adat[1]
        self.ido_be = adat[2]

        self.lehajto = None
        self.ido_ki = None

        
    def __repr__(self):
        return f"{self.behajto}, {self.lehajto}\n"


    def kiment(self, sor):
        adat = sor.strip().split()
        self.lehajto = adat[1]
        self.ido_ke = adat[2]
        

        


autok = {}

for sor in forras:
    r = Autok(sor).rendsz
    if r not in autok:
        autok[r] = Autok(sor)
    else:
        autok[r] = Autok(sor).kiment(sor)
        print(autok)
        break