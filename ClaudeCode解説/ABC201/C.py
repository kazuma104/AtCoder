S = input()
count = 0
for x in range(10000):
    digits = f"{x:04}"  # 4桁にそろえる
    ok = True
    for i, c in enumerate(S):
        if c == "o" and str(i) not in digits:
            ok = False
        if c == "x" and str(i) in digits:
            ok = False
    if ok:
        count += 1
print(count)
