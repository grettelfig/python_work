f = open("sisestatud_arvud.txt", "w", encoding="UTF-8")
kord = 0

while kord < 5:
    kasutaja_arv = input("Sisesta täisarv: ")
    kord += 1
    f.write(kasutaja_arv + "5\n")

f.close()

f = open("sisestatud_arvud.txt", "r", encoding="UTF-8")
summa = 0

for arv in f:
    summa += int(arv)

f.close()

keskmine = summa / 5

f = open("sisestatud_arvud.txt", "r", encoding="UTF-8")

print("Sisestatud arvud:", end=" ")

for arv in f:
    print(int(arv), end=" ")

f.close()

print()
print("Summa:", summa)
print("Keskmine:", keskmine)

