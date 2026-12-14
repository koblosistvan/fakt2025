forras = open('Szmodis Vince\\python\\matrix\\magassagi_adatok_50x50.txt', mode='r', encoding='utf-8')

magassag= []
for sor in forras:
    sor_adat = []
    adat = sor.strip().split('\t')
    for elem in adat:
        sor_adat.append(int(elem))

    magassag.append(sor_adat)

max_sor = 0
max_oszlop = 0
max_magassag = magassag[0][0]

for sor_i in range(len(magassag)):
    for oszlop_i in range(len(magassag[sor_i])):
        if magassag[sor_i][oszlop_i]> max_magassag:
            max_magassag = magassag[sor_i][oszlop_i]
            max_sor = sor_i
            max_oszlop = oszlop_i

print(f'A legmagasabb pont {max_magassag} magas és a {max_oszlop+1} \nszélességben és {max_sor+1} magasságban taláható')


tengerszint_alatt = 0

for sor_i in range(len(magassag)):
    for oszlop_i in range(len(magassag[sor_i])):
        if magassag[sor_i][oszlop_i]<0:
            tengerszint_alatt += 1

print(f'{tengerszint_alatt} terület van tengerszint alatt')


def delta(s1, o1, s2, o2):
    if (0 <= s1 < len(magassag)) and (0 <= o1 < len(magassag[s1])) and ( 0 <= s2 < len(magassag)) and (0 <= o2 < len(magassag[s2])):
        
        return magassag[s1][o1] - magassag[s2][o2]
    else:
        return 0


max_meredekseg = 0

for sor_i in range(len(magassag)):
    for oszlop_i in range(len(magassag[sor_i])):
        if abs(delta(sor_i, oszlop_i, sor_i, oszlop_i+1)) > max_meredekseg:
            max_meredekseg = abs(delta(sor_i, oszlop_i, sor_i, oszlop_i+1))

        if abs(delta(sor_i, oszlop_i, sor_i+1, oszlop_i)) > max_meredekseg:
            max_meredekseg = abs(delta(sor_i, oszlop_i, sor_i+1, oszlop_i))

print(f'A legmeredekebb fal {max_meredekseg} m')

csucs = []
csucs_sor = []
csucs_oszlop = []

for sor_i in range(len(magassag)):
    for oszop_i in range(len(magassag[sor_i])):
        if (delta(sor_i, oszlop_i, sor_i, oszlop_i+1)>=0 and (delta(sor_i, oszlop_i, sor_i+1, oszlop_i))>=0):
            csucs.append(magassag[sor_i][oszop_i])


print(csucs)




print('Vége')