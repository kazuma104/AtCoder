N, M = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
TOP = 2 * 10**5
who = [-1] * (TOP + 1)
low = TOP + 1
for i, a in enumerate(A, 1):
    if a < low:
        for b in range(a, low):
            who[b] = i
        low = a
print("\n".join(str(who[b]) for b in B))
