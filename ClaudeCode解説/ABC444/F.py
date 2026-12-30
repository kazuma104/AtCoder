import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []

    def possible(A, M, x):
        need = (len(A) + M + 1) // 2  # 必要な、長い棒の本数
        free = 0  # 変わらない切り方の回数
        longs = 0
        good = -len([a for a in A if a >= x])  # 1 増える切り方の回数
        pieces = []  # 長い棒の (長さ, 本数)
        for a in A:
            if a < x:
                free += a - 1
                continue
            d = (a // x).bit_length() - 1
            n = 1 << d
            v = a >> d
            more = a & n - 1  # 長さ v + 1 の本数
            if v + 1 == 2 * x:
                pieces.append((x, 2 * more))
                longs += more
            else:
                pieces.append((v + 1, more))
            pieces.append((v, n - more))
            longs += n
        good += longs
        if good >= M:
            return longs - good + M >= need
        if longs < need:
            return False
        for v, c in pieces:
            if v == 2 * x - 1:
                free += c * (x - 1)
        rest = M - good - free
        if rest <= 0:
            return True
        # 長い棒を、長い順にあきらめる
        lose = longs - need
        pieces.sort(reverse=True)
        for v, c in pieces:
            if v == 2 * x - 1:
                v = x  # 1 回切って、x になっている
                pieces.append((x, c))
                continue
            k = min(lose, c)
            rest -= k * (v - 1)
            lose -= k
            if rest <= 0:
                return True
            if lose == 0:
                return False
        return False

    for _ in range(data[0]):
        N, M = data[p], data[p + 1]
        A = data[p + 2:p + 2 + N]
        p += 2 + N
        low, high = 1, max(A) + 1
        while high - low > 1:
            x = (low + high) // 2
            if possible(A, M, x):
                low = x
            else:
                high = x
        out.append(low)
    print("\n".join(map(str, out)))


main()
