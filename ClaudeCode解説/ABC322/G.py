def main():
    N, X = map(int, input().split())
    MOD = 998244353
    ans = 0

    def ways(b):  # Σ_{i=1}^{b} min(10, i)
        if b <= 0:
            return 0
        if b <= 10:
            return b * (b + 1) // 2
        return 55 + 10 * (b - 10)

    # 2 桁
    for d in range(1, 10):
        if X % d == 0:
            top = N - X // d
            if top >= d + 1:
                ans += ways(top) - ways(d)
    # 3 桁以上
    diff = 1
    while diff * (diff + 4) <= X:  # b >= 2
        b = 2
        while diff * (2 * b + diff) <= X and b + diff <= N:
            a = b + diff
            w = [diff]
            p, q = a, b
            while True:
                p *= a
                q *= b
                if p - q > X:
                    break
                w.append(p - q)
            limit = min(10, b)
            rest = X
            for x in reversed(w):
                d = rest // x
                if d >= limit:
                    break
                rest -= d * x
            else:
                if rest == 0:
                    ans += limit
            b += 1
        diff += 1
    print(ans % MOD)


main()
