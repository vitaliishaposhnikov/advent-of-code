
# python test ordner für Tag 1
# 4 Leerzeichen = end

#test py syntax im Vegleich zu LUA und JS
val = [0, 1, 2]

for _, val in enumerate(val):
    print(val) #/test completed

# Aufgabe / Task 1

# neue Format lernen UTF-8 = ein standard
#r = read*
datai = open("day01.txt", "r", encoding="utf-8")

textTable01 = datai.read().splitlines()
#text01 = text01.splitlines() # aus "555\n555\n555" wird ["555", "555", "555"]

datai.close() # wichtig, um Systemressourcen freizugeben, ja :)

nummers = {}
for line in textTable01:
    n = int(line)
    if n in nummers:
        nummers[n] = nummers[n] + 1
    else:
        nummers[n] = 1

pairs = []
for n in nummers:
    pairs.append((nummers[n], n))
pairs.sort()

p1 = 1
for i in range(len(pairs) - 3, len(pairs)):
    p1 = p1 * pairs[i][1]
print("Part 1:", p1)

p2 = 1
for i in range(3):
    p2 = p2 * pairs[i][1]
print("Part 2:", p2)
