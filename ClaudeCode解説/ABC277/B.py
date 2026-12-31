N = int(input())
S = [input() for _ in range(N)]
ok = len(set(S)) == N
for s in S:
    if s[0] not in "HDCS" or s[1] not in "A23456789TJQK":
        ok = False
print("Yes" if ok else "No")
