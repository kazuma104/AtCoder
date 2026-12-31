N = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
da = [a[i] ^ a[(i + 1) % N] for i in range(N)]
db = [b[i] ^ b[(i + 1) % N] for i in range(N)]

# fail[i] = db の先頭 i 個で、先頭と末尾が一致する最大の長さ
fail = [0] * (N + 1)
j = 0
for i in range(1, N):
    while j > 0 and db[i] != db[j]:
        j = fail[j]
    if db[i] == db[j]:
        j += 1
    fail[i + 1] = j

ans = []
j = 0
for i in range(2 * N - 1):
    d = da[i % N]
    while j > 0 and (j == N or d != db[j]):
        j = fail[j]
    if j < N and d == db[j]:
        j += 1
    if j == N:
        k = i - N + 1
        ans.append(f"{k} {a[k] ^ b[0]}")
print("\n".join(ans))
