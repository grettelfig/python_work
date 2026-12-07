f = open("arvud.txt", encoding="UTF-8") 
suurim = None
väikseim = None
vahe = 0

for rida in f:
    arv = int(rida.strip())

    if suurim is None or suurim < arv:
        suurim = arv

    if väikseim is None or arv < väikseim:
        väikseim = arv

vahe = suurim - väikseim

print("suurim:", suurim)
print("väikseim:", väikseim)
print("vahe:", vahe)

f.close()