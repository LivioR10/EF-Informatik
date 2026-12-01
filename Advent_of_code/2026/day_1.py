count_liste = []
with open("./texte/input.txt") as file:
    raw = file.read()
liste = [int(x) for x in raw.split("\n") if x.strip()]
for j in range(1999):
    count= 0
    for i in range(1999):
        if liste[i] == liste[j]:
            count += 1
    count_liste.append(count)
for i in range(3):
    zahlen = min(count_liste)
    index = count_liste.index(zahlen)
    print(liste[index])
    gesucht = liste[index]
    for j in range(len(liste)):
        if liste[j] == gesucht:
            count_liste[j] = float("inf")