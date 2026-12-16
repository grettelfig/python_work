from urllib.request import urlopen

failveebis = urlopen("https://raw.githubusercontent.com/github/gitignore/main/Python.gitignore")
baidid = failveebis.read()
tekst = baidid.decode("utf-8")
failveebis.close()
print(tekst)
