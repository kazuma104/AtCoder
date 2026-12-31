from collections import Counter

N, M = map(int, input().split())
c = Counter(input().split())
ok = True
for b in input().split():
    if c[b] == 0:
        ok = False
    c[b] -= 1
print("Yes" if ok else "No")
