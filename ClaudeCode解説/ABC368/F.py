N = int(input())
A = list(map(int, input().split()))
TOP = max(A)
smallest = list(range(TOP + 1))
for p in range(2, int(TOP**0.5) + 1):
    if smallest[p] == p:
        for x in range(p * p, TOP + 1, p):
            if smallest[x] == x:
                smallest[x] = p
count = [0] * (TOP + 1)
for x in range(2, TOP + 1):
    count[x] = count[x // smallest[x]] + 1
result = 0
for a in A:
    result ^= count[a]
print("Anna" if result else "Bruno")
