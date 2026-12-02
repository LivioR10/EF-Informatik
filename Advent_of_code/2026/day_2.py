'''with open("./texte/input_day_2.txt") as file:
    raw = file.read().strip()
raw = "vrvbvg"
count = 0
text = "roygbv"
position = 0

def rechnen(i):
    global count

    for j in range(i, 6):
        if i == 5:
            continue
        elif raw.find(text[i+1]) == j:
            count += j

for i in range(6):
    if raw.count(text[i]) == 1:
        rechnen(i)
    else:
        count += (raw.count(text[i]) - 1) * 6
        rechnen(i)

    count += raw.count(text[i])

count += 5
for i in range(len(raw)):
    for j in range(6):
        if raw[i] == text[j]:
            schritte = (j - position) % 6
            if schritte == 0:
                schritte = 6
            count += schritte
            position = j

print(count)'''
with open("./texte/input_day_2.txt") as file:
    raw = file.read().strip()

count = 0
text = "roygbv"
position = 0

def rechnen():
    global count, position, raw

    while len(raw) > 0:
        best_distance = 0
        best_color = ""

        for color in raw:
            j = text.index(color)

            schritte = (j - position) % 6
            if schritte == 0:
                schritte = 6

            if schritte > best_distance:
                best_distance = schritte
                best_color = color

        count += best_distance
        position = text.index(best_color)
        raw = raw.replace(best_color, "", 1)

rechnen()

print(count)