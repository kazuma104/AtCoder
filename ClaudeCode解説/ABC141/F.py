N = int(input())
A = list(map(int, input().split()))

X = 0
for a in A:
    X ^= a

basis = []  # 大きい順に保つ
for a in A:
    a &= ~X  # X が 1 の桁を消す
    for b in basis:
        a = min(a, a ^ b)  # b の一番上の桁を消す
    if a > 0:
        basis.append(a)
        basis.sort(reverse=True)

best = 0
for b in basis:
    best = max(best, best ^ b)
print(X + 2 * best)
