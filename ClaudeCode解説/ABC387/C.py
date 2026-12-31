def count(X):  # X 以下のヘビ数
    s = list(map(int, str(X)))
    n = len(s)
    f = s[0]
    total = 0
    for k in range(1, n - 1):  # 短いもの
        for d in range(1, 10):
            total += d**k
    if n == 1:
        return 0
    for d in range(1, f):
        total += d ** (n - 1)
    for i in range(1, n):
        total += min(s[i], f) * f ** (n - 1 - i)
        if s[i] >= f:
            return total
    return total + 1


L, R = map(int, input().split())
print(count(R) - count(L - 1))
