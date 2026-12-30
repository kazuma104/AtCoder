from math import lcm


def main():
    N, *A = map(int, input().split())
    MOD = 998244353
    a, b, c = A
    dp = {(0, 0, 0, 7): 1}  # 余り 3 つと、N とぴったり同じかのビット
    choices = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
    for k in range(N.bit_length() - 1, -1, -1):
        top = N >> k & 1
        # 同じかのビット t と選び方から、次の t を先に計算する
        table = []
        for t in range(8):
            row = []
            for p in choices:
                new = 0
                for i in range(3):
                    if t >> i & 1:
                        if p[i] > top:
                            break
                        if p[i] == top:
                            new |= 1 << i
                else:
                    row.append((*p, new))
            table.append(row)
        new = {}
        for (x, y, z, t), ways in dp.items():
            for p, q, r, s in table[t]:
                key = ((2 * x + p) % a, (2 * y + q) % b, (2 * z + r) % c, s)
                new[key] = (new.get(key, 0) + ways) % MOD
        dp = new
    ans = sum(ways for (x, y, z, t), ways in dp.items() if x == y == z == 0)
    ans -= 1 + N // lcm(a, b) + N // lcm(b, c) + N // lcm(a, c)
    print(ans % MOD)


main()
