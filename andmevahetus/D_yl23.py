
from urllib.request import urlopen

failveebis = urlopen("https://raw.githubusercontent.com/github/gitignore/main/Python.gitignore")
baidid = failveebis.read()
tekst = baidid.decode("utf-8")
read = tekst.splitlines()
failveebis.close()

for i in range(min(10, len(read))):
    print(i + 1, read[i])