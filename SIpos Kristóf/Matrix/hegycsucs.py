forras = open('Sipos Kristóf\Matrix\magassagi_adatok_50x50.txt', mode='r', encoding='utf-8')
forras.close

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

print(f'\nA legmagasabb hegycsúcs a ({max_oszlop+1}, {max_sor+1}) kordinátákon található, és {max_magassag} egység magas.')

#tengerszint alatt
tengerszint_alatt = 0
for sor_index in range(len(magassag)):
    for oszlop_index in range(len(magassag[sor_index])):
        if magassag[sor_index][oszlop_index] < 0:
            tengerszint_alatt += 1
print(f'A tengerszint alatt {tengerszint_alatt} pont van')

#delta
def delta(s1, o1, s2, o2):
    if ( 0 <= s1 < len(magassag)) and (0 <= o1 < len(magassag[s1])) and ( 0 <= s2 < len(magassag)) and (0 <= o2 < len(magassag[s2])):
        return magassag[s1][o1] - magassag[s2][o2]
    else:
        return 0

#Meredek fal
max_meredekseg = 0
for sor_index in range(len(magassag)-1):
    for oszlop_index in range(len(magassag[sor_index])-1):
        if abs(magassag[sor_index][oszlop_index] - magassag[sor_index][oszlop_index+1]) > max_meredekseg:
            max_meredekseg = abs(magassag[sor_index][oszlop_index] - magassag[sor_index][oszlop_index+1])

        if abs(magassag[sor_index][oszlop_index] - magassag[sor_index+1][oszlop_index]) > max_meredekseg:
            max_meredekseg = abs(magassag[sor_index][oszlop_index] - magassag[sor_index+1][oszlop_index])
print(f'A legmeredekebb fal {max_meredekseg} egységet növekedik egy egységen.')

#csúcsok
hg = []
hg_sor = []
hg_oszlop = []
for sor_index in range(len(magassag)-1):
    for oszlop_index in range(len(magassag[sor_index])-1):
        if delta(sor_index,oszlop_index,sor_index+1,oszlop_index) and  delta(sor_index,oszlop_index,sor_index-1,oszlop_index) and delta(sor_index,oszlop_index,sor_index,oszlop_index+1) and (sor_index,oszlop_index,sor_index,oszlop_index-1) < magassag[sor_index][oszlop_index]:
            hg_sor.append(sor_index)
            hg_oszlop.append(oszlop_index)
            hg.append(magassag[sor_index][oszlop_index])
print(f'A hegycsúcsok {hg} magasak, és a ({hg_oszlop},{hg_sor}) kordinátákon találhatóak meg.\n')





