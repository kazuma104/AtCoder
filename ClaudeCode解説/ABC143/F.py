N = int(input())
A = list(map(int, input().split()))

count = [0] * (N + 1)
for a in A:
    count[a] += 1

kinds = [0] * (N + 2)  # kinds[x] = x 枚以上ある数の種類
for c in count:
    kinds[c] += 1
kinds[0] = 0
for x in range(N - 1, 0, -1):
    kinds[x] += kinds[x + 1]

f = [0] * (N + 1)
total = 0  # Σ min(c, x)
for x in range(1, N + 1):
    total += kinds[x]
    f[x] = total // x

ans = []
x = N
for K in range(1, N + 1):
    while x > 0 and f[x] < K:
        x -= 1
    ans.append(x)
print("\n".join(map(str, ans)))
