punktid = [78, 45, 92, 67, 34, 100, 56, 81]

def keskmine(punktid):
    kesk = sum(punktid) / len(punktid) 

    return kesk

def parim_tulemus(punktid):
    suurim = None
    for arv in punktid:
        if suurim is None or suurim < arv:
            suurim = arv

    return suurim


def norgim_tulemus(punktid):
    väikseim = None
    for arv in punktid:
        if väikseim is None or arv < väikseim:
            väikseim = arv

    return väikseim

def edukate_arv(punktid, piir=50):
    edukad = 0
    for arv in punktid:
        if arv >= piir:
            edukad += 1 

    return edukad


print(keskmine(punktid))
print(parim_tulemus(punktid))
print(norgim_tulemus(punktid))
print(edukate_arv(punktid, piir=50))