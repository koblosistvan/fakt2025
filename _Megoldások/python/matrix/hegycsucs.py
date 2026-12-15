forras = open('_Megoldások\\python\\matrix\\magassagi_adatok_50x50.txt', mode='r', encoding='utf-8')

magassag = []
for sor in forras:
    sor_adat = []
    adat = sor.strip().split('\t')
    for elem in adat:
        sor_adat.append(int(elem))
    
    magassag.append(sor_adat)

max_sor = 0
max_oszlop = 0
max_magassag = magassag[0][0]

for sor_index in range(len(magassag)):
    for oszlop_index in range(len(magassag[sor_index])):
        if magassag[sor_index][oszlop_index] > max_magassag:
            max_magassag = magassag[sor_index][oszlop_index]
            max_sor = sor_index
            max_oszlop = oszlop_index

print(f'A legmagasabb hegycsúcs a ({max_oszlop+1}, {max_sor+1}) pontban található és {max_magassag} m magas')


# hány pont van tengerszint alatt?

def delta(s1, o1, s2, o2):
    if ( 0 <= s1 < len(magassag) ) \
        and ( 0 <= o1 < len(magassag[s1]) ) \
        and ( 0 <= s2 < len(magassag) ) \
        and ( 0 <= o2 < len(magassag[s2]) ):
        return magassag[s1][o1] - magassag[s2][o2]
    else:
        return 0

# legmeredekebb fal
max_meredekseg = 0
for sor_index in range(len(magassag)):
    for oszlop_index in range(len(magassag[sor_index])):
        if abs(delta(sor_index, oszlop_index, sor_index, oszlop_index+1)) > max_meredekseg:
            max_meredekseg = abs(delta(sor_index, oszlop_index, sor_index, oszlop_index+1))

        if abs(delta(sor_index, oszlop_index, sor_index+1, oszlop_index)) > max_meredekseg:
            max_meredekseg = abs(delta(sor_index, oszlop_index, sor_index+1, oszlop_index))

print(f'A legmeredekebb fal {max_meredekseg} m-t emelkedik egy méteren.')

# listázd ki a csúcsok koordinátáit és magasságait egy fájlba!
szomszédok = [
    [-1,-1],
    [-1, 0],
]
magasabb = True
for szomszéd in szomszédok:
    if magassag[sor_index][oszlop_index] < magassag[sor_index+szomszéd[0]][oszlop_index+szomszéd[1]]:
        magasabb = False
print('Vége.')
