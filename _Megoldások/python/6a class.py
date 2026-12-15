forras = open('_Megoldások\\python\\6a-hallgatok.txt', mode='r', encoding='utf-8')
forras.readline()

class Hallgato:
    szul_ev: int
    szul_ho: int
    szul_nap: int
    kezdes_eve: int
    vegzes_eve: int

    def __init__(self, sor):
        adat = sor.strip().split()

        self.szul_ev = int(adat[0])
        self.szul_ho = int(adat[1])
        self.szul_nap = int(adat[2])
        self.kezdes_eve = int(adat[3])
        self.vegzes_eve = int(adat[4])

        self.diploma_kor = self.vegzes_eve - self.szul_ev
        self.szulinap = f'{self.szul_ho:0>2d}.{self.szul_nap:0>2d}'
        self.szul_ido = f'{self.szul_ev}.{self.szul_ho:0>2d}.{self.szul_nap:0>2d}'

    def __repr__(self):
        return f'{self.szul_ev}.{self.szul_ho:0>2d}.{self.szul_nap:0>2d} {self.kezdes_eve}-{self.vegzes_eve}'

hallgatok = []
for sor in forras:
    hallgatok.append(Hallgato(sor))

# 1. feladat
kor = 26 #int(input('Adj meg egy életkort: '))
for hallgato in hallgatok:
    if hallgato.diploma_kor < kor:
        print('Van ennél fiatalabban végzett hallgató.')
        break
else:
    print('Nincs ennél fiatalabban végzett hallgató.')

# 2. feladat
szulinap = '01.08'
for hallgato in hallgatok:
    if hallgato.szulinap == szulinap:
        print(f'Van olyan hallgató, akinek a szülinapja {szulinap}.')
        break
else:
    print(f'Nincs olyan hallgató, akinek a szülinapja {szulinap}.')

# 3. feladat
legfiatalabb = hallgatok[0]
for hallgato in hallgatok:
    if hallgato.diploma_kor < legfiatalabb.diploma_kor:
        legfiatalabb = hallgato
print(f'A legfiatalabban diplomázott hallgató születési dátuma: {legfiatalabb.szul_ido}.')

# 4. feladat

print('Vége.')