f = open("tervitus.txt", encoding="UTF-8")
loendur = 1

for rida in f:
    if loendur > 3:
        break
    else:
        print(str(loendur )+ ". "  + rida)
        loendur += 1

f.close()