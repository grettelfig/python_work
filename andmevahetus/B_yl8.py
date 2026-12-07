f = open("arvud.txt", encoding="UTF-8") 
paarisarvud = []
paaritud_arvud = []

for arv in f:
    if int(arv) % 2 == 0:
        paarisarvud.append(arv)
    else:
        paaritud_arvud.append(arv)

print(paarisarvud)
print(paaritud_arvud)

f.close()