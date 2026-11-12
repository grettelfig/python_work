nimed = ["Mari", "Jaan", "Kati"]
punktid = [87, 64, 95]
# Järjendid on omavahel seotud indeksite kaudu:

# nimed[0] – "Mari" ja punktid[0] – 87

# nimed[1] – "Jaan" ja punktid[1] – 64

# nimed[2] – "Kati" ja punktid[2] – 95

# See tähendab, et sama indeksiga elemendid kuuluvad samale õpilasele.

# Õpilase lisamisel tuleb lisada nimi ühte järjendisse ja punktisumma teise järjendisse.

def lisa_opilane(nimed, punktid, nimi, tulemus):

    nimed.append(nimi)
    punktid.append(tulemus)


nimi = input("Lisa õpilane: ")
tulemus = int(input("Sisesta õpilase punktid: "))
    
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

def leia_keskmine(punktid):
    if len(punktid) == 0:
        return None
    else:
        kesk = sum(punktid) / len(punktid) 
    
    return kesk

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
    for i in range(len(nimed)):
        print(nimed[i], punktid[i], arvuta_hinne(punktid[i]))

def kuva_statistika(nimed, punktid):
    print("=================================")
    print("KLASSI STATISTIKA")
    print("=================================")
    print("")
    print("Õpilasi kokku: ", len(nimed))
    print("Keskmine punktisumma: ", round(leia_keskmine(punktid), 2))
    print("Parim tulemus: ", leia_parim(nimed, punktid))
    print("Nõrgim tulemus: ", leia_norgim(nimed, punktid))
    print("")
    print("Hinnete jaotus:")
    for hinne in range(5, 0, -1):
        arv = 0

        for p in punktid:
            if arvuta_hinne(p) == hinne:
                arv += 1

        if arv == 1:
            print("Hinne", hinne, ":", arv, "õpilane")
        else:
            print("Hinne", hinne, ":", arv, "õpilast")


def otsi_opilane(nimed, punktid, nimi):
    if nimi in nimed:
        i = nimed.index(nimi)
        print("Õpilane: ", nimi)
        print("Punktid: ", punktid[i])
    else:
        print("Viga. Õpilast ei leitud.")


def otsi_opilane(opilased, nimi):

def kuva_menuu():
    print("=================================")
    print("ÕPILASTE HINNETE SÜSTEEM")
    print("=================================")
    print("")
    print("1. Lisa õpilane")
    print("2. Kuva kõik õpilased")
    print("3. Kuva klassi statistika")
    
