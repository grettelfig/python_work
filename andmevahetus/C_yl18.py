f = open("sisestatud_arvud.txt", "w", encoding="UTF-8")
kord = 0
arvud = f.readlines()

while kord < 5:
    kasutaja_arv = input("Sisesta täisarv: ")
    arv += 1
    f.write(kasutaja_arv + "\n")

arvud = f.readlines()

for arv in arvud:
    summa += int(arv)

keskmine = summa / len(summa)

for arv in arvud:
    print(int(arv), end=" ")

print("Summa: ", summa)
print("Keskmine: ", keskmine)

