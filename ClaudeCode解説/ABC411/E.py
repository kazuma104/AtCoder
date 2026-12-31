import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    # (値, さいころの番号) を1つの整数にまとめて、速く並べる
    faces = sorted([a << 17 | i // 6 for i, a in enumerate(data[1:])])
    inverse = [0] + [pow(c, -1, MOD) for c in range(1, 7)]
    count = [0] * N
    zero = N
    product = pow(inverse[6], N, MOD)
    before = 0
    ans = 0
    for f in faces:
        a, i = f >> 17, f & (1 << 17) - 1
        c = count[i]
        if c == 0:
            zero -= 1
        else:
            product = product * (c + 1) % MOD * inverse[c] % MOD
        count[i] = c + 1
        if zero == 0:
            ans += a * (product - before)
            before = product
    print(ans % MOD)


main()
