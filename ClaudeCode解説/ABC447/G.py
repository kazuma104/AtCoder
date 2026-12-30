import sys
from bisect import insort


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    K, A = data[1::2], data[2::2]

    def add(top, k, a):  # ジャンルごとの最大の、上位 4 つを更新する
        for i in range(len(top)):
            if top[i][1] == k:
                if top[i][0] >= a:
                    return
                del top[i]
                break
        top.append((a, k))
        top.sort(reverse=True)
        del top[4:]

    def pairs(top, k):  # k 以外の上位 3 つから 2 つを選ぶ
        t = [x for x in top if x[1] != k][:3]
        for i in range(len(t)):
            for j in range(i):
                yield t[i][0] + t[j][0], t[i][1], t[j][1]

    def needed(kept, e, x, y, z):  # e と組めて、kept のどれとも組めない後半があるか
        for v, a, b, c in kept:
            if x == a or x == b or x == c or y == c or z == c:
                continue
            if x == 0:
                for g in (a, b, c):
                    if g != e[1] and g != e[2] and g != e[3] and needed(kept, e, g, y, z):
                        return True
            if c != e[3]:
                if y == 0:
                    return needed(kept, e, x, c, z)
                if z == 0:
                    return needed(kept, e, x, y, c)
            return False
        return True

    back = [None] * N
    top = []
    for i in range(N - 1, -1, -1):
        back[i] = list(pairs(top, K[i]))
        add(top, K[i], A[i])
    cands = []  # (-合計, i_1, i_2, i_3 のジャンル)
    top = []
    ans = -1
    for i in range(N):
        x = K[i]
        for v, y, z in back[i]:
            for w, a, b, c in cands:
                if x != a and x != b and x != c and y != c and z != c:
                    if v - w + A[i] > ans:
                        ans = v - w + A[i]
                    break
        for v, a, b in pairs(top, x):
            insort(cands, (-v - A[i], a, b, x))
        if len(cands) > 100:
            kept = []
            for e in cands:
                if needed(kept, e, 0, 0, 0):
                    kept.append(e)
            cands = kept
        add(top, x, A[i])
    print(ans)


main()
