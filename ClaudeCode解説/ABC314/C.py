N, M = map(int, input().split())
S = input()
places = [[] for _ in range(M + 1)]
for i, c in enumerate(map(int, input().split())):
    places[c].append(i)
T = [""] * N
for p in places:
    for i in range(len(p)):
        T[p[i]] = S[p[i - 1]]
print("".join(T))
