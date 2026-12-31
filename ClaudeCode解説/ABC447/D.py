a = ab = abc = 0
for c in input():
    if c == "A":
        a += 1
    elif c == "B":
        if a:
            a -= 1
            ab += 1
    elif ab:
        ab -= 1
        abc += 1
print(abc)
