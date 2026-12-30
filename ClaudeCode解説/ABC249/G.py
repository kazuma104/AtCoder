import sys
input = sys.stdin.readline


def make_basis(vectors):
    basis = {}  # 一番上のビット → 数
    for x in vectors:
        while x > 0:
            h = x.bit_length()
            if h not in basis:
                basis[h] = x
                break
            x ^= basis[h]
    return basis


def main():
    N, K = map(int, input().split())
    cards = [tuple(map(int, input().split())) for _ in range(N)]
    basis = make_basis([(a << 30) | b for a, b in cards])
    independent = len(basis) == N
    # 少ない数のカードに置きかえる
    cards = [(x >> 30, x & (1 << 30) - 1) for x in basis.values()]

    best = -1
    cases = [(0, K)]  # (自由な下のビットの数, 上の部分の目標)
    for i in range(30):
        if K >> i & 1:
            cases.append((i, (K >> i) ^ 1))
    for i, goal in cases:
        b = make_basis([(a >> i) << 30 | y for a, y in cards])
        x = 0
        for h in range(60, 0, -1):
            now = x >> (h - 1) & 1
            want = goal >> (h - 31) & 1 if h > 30 else 1
            if now != want and h in b:
                x ^= b[h]
        if x >> 30 == goal:
            best = max(best, x & (1 << 30) - 1)

    if best == 0 and independent:
        # 1 枚以上選んで、裏が 0 になるものの中で、表の最小を調べる
        b = make_basis([y << 30 | a for a, y in cards])
        zero = [x for h, x in b.items() if h <= 30]
        if not zero or min(zero) > K:
            best = -1
    print(best)


main()
