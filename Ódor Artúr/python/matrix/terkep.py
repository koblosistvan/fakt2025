forras = open(r"Ódor Artúr\python\matrix\magassagi_adatok_50x50.txt", mode="r", encoding="utf-8")
magassag=[]
for sor in forras:
    sor_adat = []
    adat = sor.strip().split("\t")
    for elem in adat:
        sor_adat.append(int(elem))
    magassag.append(sor_adat)

max_y = 0
max_x = 0
for y in range(len(magassag)):
    for x in range(len(magassag[y])):
        if magassag[max_y][max_x] < magassag[y][x]:
            max_y = y
            max_x = x
print(f"A legmagasabb pont: {magassag[max_y][max_x]}")

tengerszint_alatt = 0

for y in range(len(magassag)):
    for x in range(len(magassag[y])):
        if magassag[y][x] < 0:
            tengerszint_alatt +=1

print(f"{tengerszint_alatt} adat van a tengerszint alatt.")


def delta(s1, o1, s2, o2):
    if (0<= s1 < len(magassag)) and (0<=o1 < len(magassag[s1])) and (0<= s2 < len(magassag)) and (0<=o2 < len(magassag[s2])):
        return magassag[s1][o1] - magassag[s2][o2]
    else:
        return 0

emelkedo = 0
for y in range(len(magassag)):
    for x in range(len(magassag[y])):
        if abs(delta(y,x,y,x+1)) > emelkedo:
            emelkedo = abs(delta(y,x,y,x+1))
        if abs(delta(y,x,y+1,x)) > emelkedo:
            emelkedo = abs(delta(y,x,y+1,x))
print(emelkedo)

csucsok = []
for y in range(len(magassag)):
    for x in range(len(magassag[y])):
        if delta(y,x,y,x-1) > 0 and delta(y,x,y,x+1) > 0 and delta(y,x,y-1,x) > 0 and delta(y,x,y+1,x) > 0:
            csucs = [f"x: {x+1}", f"y: {y+1}", f"m: {magassag[y][x]}"]
            csucsok.append(csucs)
for a in csucsok:
    print(a)