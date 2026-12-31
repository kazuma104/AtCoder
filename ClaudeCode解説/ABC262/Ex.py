import sys
from bisect import bisect_left, bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[:3]
    MOD = 998244353
    queries = sorted(zip(data[5::3], data[3::3], data[4::3]))  # X の小さい順
    following = list(range(N + 2))  # まだ決まっていない次の場所

    def find(x):
        while following[x] != x:
            following[x] = following[following[x]]
            x = following[x]
        return x

    ans = 1
    free = N
    i = 0
    while i < Q:
        X = queries[i][0]
        group = []
        places = []  # 上限が X の場所
        while i < Q and queries[i][0] == X:
            _, l, r = queries[i]
            group.append((l, r))
            p = find(l)
            while p <= r:
                places.append(p)
                following[p] = p + 1
                p = find(p)
            i += 1
        places.sort()
        k = len(places)
        free -= k
        need = [0] * (k + 1)  # need[b] = b 番目まで進んだとき、最後の X は need[b] 番目以降
        for l, r in group:
            a = bisect_left(places, l) + 1
            b = bisect_right(places, r)
            if a > b:  # X になれる場所がない
                print(0)
                return
            if need[b] < a:
                need[b] = a
        # weight[j] = f[j] ÷ X^j の形で持つと、あとで引きやすい
        inv = pow(X, MOD - 2, MOD)
        weight = [1] + [0] * k
        S = 1  # weight の合計（本当の合計は S × X^今の番号）
        power = 1
        head = 0  # ここより前は、もう引いた
        inv_power = 1
        for j in range(1, k + 1):
            inv_power = inv_power * inv % MOD
            # f[j] = S × X^(j-1)、weight[j] = f[j] ÷ X^j
            weight[j] = S * inv % MOD
            S += weight[j]
            while head < need[j]:
                S -= weight[head]
                head += 1
            S %= MOD
            power = power * X % MOD
        ans = ans * S % MOD * power % MOD
    print(ans * pow(M + 1, free, MOD) % MOD)


main()
