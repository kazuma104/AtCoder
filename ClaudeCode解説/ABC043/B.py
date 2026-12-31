t = ""
for c in input():
    if c == "B":
        t = t[:-1]
    else:
        t += c
print(t)
