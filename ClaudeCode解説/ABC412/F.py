N, C = map(int, input().split())
B = list(map(int, input().split()))
MOD = 998244353
T = sum(B)
B[C - 1] += 1
TOP = 3002
count = [0] * TOP
for b in B:
    count[b] += 1
less = T + 1  # 枚数が b 以下の色の、枚数の合計
s = 0  # 枚数が多い色の B_j E_j の合計
for b in range(TOP - 1, 0, -1):
    if count[b] == 0:
        continue
    E = (T + s) * pow(T - (less - b), -1, MOD) % MOD
    if b == B[C - 1]:
        print(E)
        break
    s = (s + count[b] * b * E) % MOD
    less -= count[b] * b
