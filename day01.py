
# python test ordner für Tag 1
# 4 Leerzeichen = end

#test py syntax im Vegleich zu LUA und JS
testNums = [0, 1, 2]

for _, val in enumerate(testNums):
    print(val) #/test completed

# Aufgabe / Task 1 ----------------------------------------------------------------

# neues Format lernen UTF-8 = ein standard / changed from UTF-16 to UTF-8

datai = open("day01.txt", "r", encoding="utf-8") 
# open file / r = read*

textTable01 = datai.read().splitlines() # Kurzer als noch eine Varriable zu erstellen, da wir die Liste direkt brauchen
#text01 = text01.splitlines() # aus 111 222 333 wird ["555", "555", "555"]
#print(textTable01) #läuft!

datai.close() 
# wichtig, um Systemressourcen freizugeben, ja :)

nummers = {}
for line in textTable01:
    n = int(line) # to nums
    if not n in nummers:
        nummers[n] = 1 # wenn nicht es in Tabelle gibt'S, dann auf 1 setzen
    else: 
        nummers[n] += 1 # besser als: nummers[n] = nummers[n] + 1 / bei lua gelernt :)

# Problem wie kann man in Python die Tabelle sortieren?
# t = [3, 1, 2] / t.sort() = [1, 2, 3] / gut aber wie kann man [(2, 635), (7, 245), (6, 153)] sortieren?...
#sorted() oder nummers.sort() / is sortieren, aber nicht nach Wert, sondern nach Key...

#nummers = [] / n = 635 / nummers[n] = 1  kommt Fehler, da es keine Liste ist / dict = key:value / key = n / value = 1 - passt!

sort = sorted(nummers.items(), key=lambda x: x[1] , reverse = True) # sortieren nach Wert, nicht nach Key

#Antwort auf AoC
print("Antwort: ", sort[0][0] * sort[1][0] * sort[2][0]) # versucht, ja es funktioniert!
print("Antwort: ", sort[len(sort)-1][0] * sort[len(sort)-2][0] * sort[len(sort)-3][0]) # man braucht -1 um das letzte Element zu bekommen, da len( ) = 1, 2, 3 und die Liste = 0, 1, 2

#AoC Tag 1 / 3 häufigste sowie nicht häufigste Zahlen / dann ... * ... * ... * und fertig:
# 39288496 / teil 1
# 102181716 / teil 2

#alternative Lösung mit operator + ittemgetter:

from operator import itemgetter
sort2 = sorted(nummers.items(), key = itemgetter(1), reverse = True) 
print("Ant: ", sort2[0][0] * sort2[1][0] * sort2[2][0])
print("Ant: ", sort2[len(sort2)-1][0] * sort2[len(sort2)-2][0] * sort2[len(sort2)-3][0])