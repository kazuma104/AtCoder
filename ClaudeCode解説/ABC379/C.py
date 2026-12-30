N, M = map(int, input().split())
X = list(map(int, input().split()))
A = list(map(int, input().split()))
stones = 0  # 今までの石の個数
ok = True
for x, a in sorted(zip(X, A)):
    if stones < x - 1:  # 1 〜 x-1 を埋められない
        ok = False
        break
    stones += a
if ok and stones == N:
    print(N * (N + 1) // 2 - sum(x * a for x, a in zip(X, A)))
else:
    print(-1)
