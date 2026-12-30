import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    Q = data[0]
    X, Y, A, B = data[1::4], data[2::4], data[3::4], data[4::4]
    answer = [0] * Q
    BIG = 1 << 62

    # sign = 1：上半分の方向、-1：下半分の方向（全部マイナスにして考える）
    for sign in (1, -1):
        queries = []
        for i in range(Q):
            a, b = A[i] * sign, B[i] * sign
            if b > 0:
                queries.append((a * BIG // b, i))  # a/b の順に並べる
            elif b == 0 and a > 0:
                queries.append((BIG * BIG, i))  # 真横は最後
        if not queries:
            continue
        queries.sort()
        place = [-1] * Q
        SIZE = 1
        while SIZE < len(queries):
            SIZE *= 2
        qa = []
        qb = []
        for k in range(SIZE):
            i = queries[min(k, len(queries) - 1)][1]
            qa.append(A[i] * sign)
            qb.append(B[i] * sign)
        for k, (_, i) in enumerate(queries):
            place[i] = k

        px = [0] * (2 * SIZE)  # それぞれの場所に置いた点
        py = [0] * (2 * SIZE)
        have = [False] * (2 * SIZE)
        for i in range(Q):
            x, y = X[i] * sign, Y[i] * sign
            node, l, r = 1, 0, SIZE
            while True:
                if not have[node]:
                    have[node] = True
                    px[node], py[node] = x, y
                    break
                m = (l + r) // 2
                # 真ん中で勝った方を残す
                if qa[m] * x + qb[m] * y > qa[m] * px[node] + qb[m] * py[node]:
                    x, px[node] = px[node], x
                    y, py[node] = py[node], y
                if r - l == 1:
                    break
                # 負けた方が左端で勝つなら左へ、そうでなければ右へ
                if qa[l] * x + qb[l] * y > qa[l] * px[node] + qb[l] * py[node]:
                    node, r = 2 * node, m
                else:
                    node, l = 2 * node + 1, m
            if place[i] >= 0:
                a, b = A[i] * sign, B[i] * sign
                best = -BIG
                node = SIZE + place[i]
                while node > 0:
                    if have[node]:
                        value = a * px[node] + b * py[node]
                        if value > best:
                            best = value
                    node >>= 1
                answer[i] = best
    print("\n".join(map(str, answer)))


main()
