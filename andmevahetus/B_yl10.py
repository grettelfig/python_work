f = open("tekst.txt", encoding="UTF-8")
kokku = 0

for rida in f:
    sõnad = rida.split()
    kokku += len(sõnad)

print("Sõnu kokku:", kokku)