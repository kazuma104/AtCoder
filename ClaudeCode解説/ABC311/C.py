N = int(input())
A = [0] + list(map(int, input().split()))
v = 1
for _ in range(N):
    v = A[v]
ring = [v]
u = A[v]
while u != v:
    ring.append(u)
    u = A[u]
print(len(ring))
print(*ring)
