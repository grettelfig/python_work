f = open("tekst.txt", encoding="UTF-8")
pikim_sõna = ""

for rida in f:
    for sõna in rida.split():
        sõna = sõna.strip(".,!?")
        if len(sõna) > len(pikim_sõna):
            pikim_sõna = sõna

print(pikim_sõna)

f.close()