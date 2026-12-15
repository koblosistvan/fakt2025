forras = open('Dobai Balint\\python 2\\matrix\\magassagi_adatok_50x50.txt', mode = 'r', encoding='utf-8')

magassag = []
for sor in forras:
    sor_adat = []
    adat = sor.strip().split('\t')
    for elem in adat:
        sor_adat.append(int(elem))




    magassag.append(sor_adat)

print('vege')
#Legmagasabb pont keresése
max_sor = 0
max_oszlop = 0
max_magassag = magassag[0][0]

for sor_index in range(len(magassag)):
    for oszlop_index in range (len(magassag[sor_index])):
        if magassag[sor_index][oszlop_index] > max_magassag:
            max_magassag = magassag[sor_index][oszlop_index]
            max_sor = sor_index
            max_oszlop = oszlop_index

print(f'A legmagasabb rész a ({max_oszlop+1},{max_sor+1}) pontban található és {max_magassag} m  magas')

#hány pont tengerszint alatt
tsz_alatt = 0
for sor_index in range(len(magassag)):
    for oszlop_index in range (len(magassag[sor_index])):
        if magassag[sor_index][oszlop_index] < 0:
            tsz_alatt +=1
print(f'{tsz_alatt} helyen van tengerszint alatt')


def deltah(s1,o1,s2,o2):
    if (0 <= s1 < len(magassag)) and (0 <= o1 < len(magassag[s1])) and (0 <= s2 < len(magassag)) and (0 <= o2 < len(magassag[s2])):
        return magassag[s1][o1] - magassag[s2][o2]
    else:
         return 0



#legmeredekebb fal
max_meredek = 0 

for sor_index in range(len(magassag)-1):
    for oszlop_index in range(len(magassag[sor_index])-1):
        if abs(deltah(sor_index , oszlop_index , sor_index, oszlop_index+1)) > max_meredek:
            max_meredek = abs(deltah(sor_index , oszlop_index , sor_index, oszlop_index+1))
        if abs(deltah(sor_index , oszlop_index , sor_index+1, oszlop_index)) > max_meredek:
                    max_meredek = abs(deltah(sor_index , oszlop_index , sor_index+1, oszlop_index))

print(f'A legmeredekebb fal {max_meredek} m-t emelkedik')

'''
        if abs(magassag[sor_index][oszlop_index] - magassag[sor_index][oszlop_index+1]) > max_meredek:
            max_meredek = abs(magassag[sor_index][oszlop_index] - magassag[sor_index][oszlop_index+1])
        if abs(magassag[sor_index][oszlop_index] - magassag[sor_index+1][oszlop_index]) > max_meredek:
            max_meredek = abs(magassag[sor_index][oszlop_index] - magassag[sor_index+1][oszlop_index])
'''


#csúcsok koordinátái és magasságai
csucs_sor = 0
csucs_oszlop = 0
csucs_magassag = magassag[0][0]


for sor_index in range(len(magassag)-1):
     for oszlop_index in range(len(magassag[sor_index])-1):
        

