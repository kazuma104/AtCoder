import sys

MOD = 998244353


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    half = (MOD + 1) // 2
    q = [1] * (2 * N + 1)  # 見えない確率
    pairs = set()
    for a, b in zip(data[1::2], data[2::2]):
        if a == b:
            q[a] = 0
        else:
            q[a] = q[a] * half % MOD
            q[b] = q[b] * half % MOD
            pairs.add((a, b) if a < b else (b, a))
    total = square = 0
    for x in q[1:]:
        total += 1 - x
        square += (1 - x) * (1 - x) % MOD
    ans = total + total * total - square
    for a, b in pairs:
        ans -= 2 * q[a] * q[b]
    print(ans % MOD)


main()
