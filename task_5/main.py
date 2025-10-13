t = str(input("ВВЕДИТЕ СТРОКУ - "))
e = []
for i,w in enumerate(t):
    if w == "е":
        e.append(i)
print(e)