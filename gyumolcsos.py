import random

def jotermes(term):
    return term >= 5


gyumolcsfak = ["almafa", "szilvafa", "eperfa", "körtefa", "barackfa", "cseresznyefa"]
gyumolcsfak.append("diofa")

osszes = 0
jo_fak = 0

for fa in gyumolcsfak:
    termes = random.randint(1, 10)
    print(fa + " - " + str(termes) + " db termes")
    osszes += termes
    if jotermes(termes):
        jo_fak += 1

atlag = osszes // len(gyumolcsfak)

print("osszesen " + str(osszes) + " db termes volt a kertben.")
print("atlagosan " + str(atlag) + " db termes volt a fakon.")
print("a kertben " + str(jo_fak) + " db fa volt, ami elegendo termest hozott.")
