nimed = ["Mari", "Jaan", "Kati"]
punktid = [87, 64, 95]
# Järjendid on omavahel seotud indeksite kaudu:

# nimed[0] – "Mari" ja punktid[0] – 87

# nimed[1] – "Jaan" ja punktid[1] – 64

# nimed[2] – "Kati" ja punktid[2] – 95

# See tähendab, et sama indeksiga elemendid kuuluvad samale õpilasele.

# Õpilase lisamisel tuleb lisada nimi ühte järjendisse ja punktisumma teise järjendisse.

def lisa_opilane(nimed, punktid, nimi, tulemus):
    if nimi == "":
        print("Viga! Nimi ei tohi olla tühi.")
    elif nimi in nimed:
        print("Viga! Selline õpilane on juba olemas.")
    elif tulemus < 0 or tulemus > 100:
        print("Viga! Punktid peavad olema 0-100.")
    else:
        nimed.append(nimi)
        punktid.append(tulemus)
        print("Õpilane lisatud!")
    
def arvuta_hinne(punktid):
    if punktid < 0 or punktid > 100:
        return None
    elif punktid >= 90:
        return 5
    elif punktid >= 75:
        return 4
    elif punktid >= 50:
        return 3
    elif punktid >= 20:
        return 2
    else:
        return 1

def leia_keskmine(punktid, komakohti=2):
    if len(punktid) == 0:
        return None
    else:
        kesk = sum(punktid) / len(punktid)
        return round(kesk, komakohti)

def leia_parim(nimed, punktid):
    suurim = None
    parim_nimi = None

    for i in range(len(punktid)):
        arv = punktid[i]

        if suurim is None or suurim < arv:
            suurim = arv
            parim_nimi = nimed[i]

    return parim_nimi, suurim

def leia_norgim(nimed, punktid):
    väikseim = None
    nõrgim_nimi = None

    for i in range(len(punktid)):
        arv = punktid[i]

        if väikseim is None or arv < väikseim:
            väikseim = arv
            nõrgim_nimi = nimed[i]

    return nõrgim_nimi, väikseim

def kuva_opilased(nimed, punktid):
    if len(nimed) == 0:
        print("Õpilasi pole.")
        return

    for i in range(len(nimed)):
        print(f"{nimed[i]}: {punktid[i]} punkti, hinne {arvuta_hinne(punktid[i])}")

def kuva_statistika(nimed, punktid):
    if len(punktid) == 0:
        print("Õpilasi pole.")
        return
    print("=================================")
    print("KLASSI STATISTIKA")
    print("=================================")
    print("")
    print("Õpilasi kokku: ", len(nimed))
    print(f"Keskmine punktisumma: {leia_keskmine(punktid):.2f}")
    parim_nimi, suurim = leia_parim(nimed, punktid)
    norgim_nimi, vaikseim = leia_norgim(nimed, punktid)

    print(f"Parim tulemus: {parim_nimi} ({suurim} p)")
    print(f"Nõrgim tulemus: {norgim_nimi} ({vaikseim} p)")
    print("")
    print("Hinnete jaotus:")
    for hinne in range(5, 0, -1):
        arv = 0

        for p in punktid:
            if arvuta_hinne(p) == hinne:
                arv += 1

        if arv == 1:
            print(f"Hinne {hinne}: {arv} õpilane")
        else:
            print(f"Hinne {hinne}: {arv} õpilast")


def otsi_opilane(nimed, punktid, nimi):
    if nimi in nimed:
        i = nimed.index(nimi)
        print("Õpilane: ", nimi)
        print("Punktid: ", punktid[i])
    else:
        print("Viga. Õpilast ei leitud.")



def kuva_menuu():
    print("=================================")
    print("ÕPILASTE HINNETE SÜSTEEM")
    print("=================================")
    print("")
    print("1. Lisa õpilane")
    print("2. Kuva kõik õpilased")
    print("3. Kuva klassi statistika")
    print("4. Otsi õpilast nime järgi ")
    print("0. Välju")
    print("")

while True:
    kuva_menuu()

    tegevus = input("Vali tegevus: ")

    if tegevus == "1":
        nimi = input("Lisa õpilane: ")

        try:
            tulemus = int(input("Sisesta õpilase punktid: "))
            lisa_opilane(nimed, punktid, nimi, tulemus)
        except ValueError:
            print("Viga! Sisesta täisarv.")

    elif tegevus == "2":
        kuva_opilased(nimed, punktid)

    elif tegevus == "3":
        kuva_statistika(nimed, punktid)

    elif tegevus == "4":
        nimi = input("Sisesta õpilase nimi: ")
        otsi_opilane(nimed, punktid, nimi)

    elif tegevus == "0":
        print("Programm lõpetatud.")
        break

    else:
        print("Viga! Proovige uuesti.")

    print("")