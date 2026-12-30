import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[:3]
    queries = []
    pos = 3
    last = [-1] * (N + 1)  # 行ごとの、最後に書きかえた時刻
    plan = [[] for _ in range(Q)]  # 時刻 t に調べる質問
    for q in range(Q):
        if data[pos] == 1:
            queries.append(data[pos:pos + 4])
            pos += 4
        else:
            t, i, x = data[pos:pos + 3]
            queries.append((t, i, x))
            pos += 3
            if t == 2:
                last[i] = q
            elif last[i] >= 0:
                plan[last[i]].append(q)

    bit = [0] * (M + 2)

    def add(i, x):
        while i <= M + 1:
            bit[i] += x
            i += i & -i

    def get(j):  # j 列目の今までの合計
        s = 0
        while j > 0:
            s += bit[j]
            j -= j & -j
        return s

    base = [0] * Q  # 質問ごとの「x − 時刻 t での合計」
    for q in range(Q):
        query = queries[q]
        if query[0] == 1:
            _, l, r, x = query
            add(l, x)
            add(r + 1, -x)
        elif query[0] == 2:
            for p in plan[q]:
                base[p] = query[2] - get(queries[p][2])
        else:
            print(base[q] + get(query[2]))


main()
