N = int(input())
pos = []
P = 0
for a in map(int, input().split()):
    pos.append(0)
    pos = [p + a for p in pos]
    P += sum(p >= 4 for p in pos)
    pos = [p for p in pos if p < 4]
print(P)
