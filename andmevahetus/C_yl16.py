f = open("ostunimekiri.txt", "w", encoding="UTF-8")

toote_nimi = input("Sisesta toode: ")

while toote_nimi != "STOP":
    f.write(toote_nimi + "\n")
    toote_nimi = input("Sisesta toode: ")

f.close()

print("Ostunimekiri salvestatud.")