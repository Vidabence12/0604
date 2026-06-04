while True:
    be = input("kerek egy egyjegyu pozitiv szamot: ")
    if be.isdigit() and len(be) == 1:
        szam = int(be)
        break

print("az ellenorzott bekeres sikeres")
if szam % 2 == 0:
    print("a bekert szam (" + str(szam) + ") paros.")
else:
    print("a bekert szam (" + str(szam) + ") paratlan.")
