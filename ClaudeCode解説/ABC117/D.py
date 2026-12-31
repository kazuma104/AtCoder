N, K = map(int, input().split())
A = list(map(int, input().split()))

X = 0
for k in range(40, -1, -1):  # 上の桁から
    ones = sum(a >> k & 1 for a in A)
    if ones < N - ones and X + (1 << k) <= K:
        X += 1 << k
print(sum(X ^ a for a in A))
