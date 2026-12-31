S = input().split()
win = {"A": 0, "B": 0, "C": 0}
for s, (p, q) in zip(S, ["AB", "AC", "BC"]):
    if s == "<":
        win[q] += 1
    else:
        win[p] += 1
for k in win:
    if win[k] == 1:
        print(k)
