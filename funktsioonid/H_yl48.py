def toote_lisamine():
    tooted = []

    toote_nimi = input("Sisesta toote nimi (lõpetamiseks ENTER): ")

    while toote_nimi != "":
        hind = float(input("Sisesta hind: "))
        kogus = int(input("Sisesta kogus: "))

        tooted.append([toote_nimi, hind, kogus])

        toote_nimi = input("Sisesta toote nimi (lõpetamiseks ENTER): ")

    return tooted


def osturea_maksumuse_arvutamine(tooted):
    maksumused = []
    
    for toode in tooted:
        hind = toode[1]
        kogus = toode[2]
        maksumus = hind * kogus 
        
        maksumused.append(maksumus)

    return maksumused

def ostukorvi_kogusumma_arvutamine(tooted):
    kogusumma = sum(osturea_maksumuse_arvutamine(tooted))
    return kogusumma


def ostukorvi_kuvamine(tooted):
    maksumused = osturea_maksumuse_arvutamine(tooted)
    
    for i in range(len(tooted)):
        toode = tooted[i]
        print(toode[0], toode[1], toode[2], round(maksumused[i], 2))

    print("Kogusumma: ", ostukorvi_kogusumma_arvutamine(tooted))

tooted = toote_lisamine()
ostukorvi_kuvamine(tooted)