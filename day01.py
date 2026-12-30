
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

text01 = datai.read()
datai.close() # wichtig, um Systemressourcen freizugeben, ja :)

text01 = text01.splitlines() # aus "555\n555\n555" wird ["555", "555", "555"]




print(text01) 