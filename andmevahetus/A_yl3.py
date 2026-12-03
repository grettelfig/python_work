f = open("nimed.txt", encoding="UTF-8")
nimed = []

for nimi in f:
    nimed.append(nimi)

print("Failis on", len(nimed), "nime.")