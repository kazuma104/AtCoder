from math import gcd, comb, factorial

N, K, P = map(int, input().split())
# c 個の輪に、K 種類の数を全部使って書く方法
onto = [sum((-1) ** (K - j) * comb(K, j) * j**c for j in range(K + 1)) % P for c in range(N + 1)]
ans = 0


def search(rest, largest, cycles, groups, size):
    # rest: 残りの頂点、largest: 次の輪の長さの上限、size: Π(l^m × m!)
    global ans
    if rest == 0:
        ans += onto[len(cycles)] * pow(2, groups, P) * pow(size, P - 2, P)
        return
    if largest == 0:
        return
    l = largest
    m = 0
    while True:  # 長さ l の輪を m 個使う
        search(rest, l - 1, cycles, groups, size * l**m * factorial(m))
        if rest < l:
            break
        groups += l // 2 + sum(gcd(l, x) for x in cycles)
        cycles = cycles + [l]
        rest -= l
        m += 1


search(N, N, [], 0, 1)
print(ans % P)
