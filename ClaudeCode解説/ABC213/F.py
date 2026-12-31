import sys
from array import array


def main():
    N = int(sys.stdin.readline())
    S = sys.stdin.readline().strip()[::-1]
    SIZE = 2 * N + 1
    go = array("i", [-1]) * (26 * SIZE)  # 文字を1つ加えたときの行き先
    link = [-1] * SIZE
    length = [0] * SIZE
    count = [0] * SIZE
    where = [0] * N  # それぞれの接頭辞の状態
    total = 1  # 状態の数
    last = 0
    for i in range(N):
        c = ord(S[i]) - 97
        now = total
        total += 1
        length[now] = i + 1
        count[now] = 1
        where[i] = now
        p = last
        while p >= 0 and go[26 * p + c] < 0:
            go[26 * p + c] = now
            p = link[p]
        if p < 0:
            link[now] = 0
        else:
            q = go[26 * p + c]
            if length[q] == length[p] + 1:
                link[now] = q
            else:  # q を2つに分ける
                clone = total
                total += 1
                length[clone] = length[p] + 1
                go[26 * clone:26 * clone + 26] = go[26 * q:26 * q + 26]
                link[clone] = link[q]
                while p >= 0 and go[26 * p + c] == q:
                    go[26 * p + c] = clone
                    p = link[p]
                link[q] = link[now] = clone
        last = now

    # 状態を長さの順に並べる
    start = [0] * (N + 2)
    for v in range(total):
        start[length[v] + 1] += 1
    for i in range(N + 1):
        start[i + 1] += start[i]
    order = [0] * total
    for v in range(total):
        order[start[length[v]]] = v
        start[length[v]] += 1

    for i in range(total - 1, 0, -1):  # 長い方から、出てくる回数を伝える
        v = order[i]
        count[link[v]] += count[v]
    f = [0] * total
    for i in range(1, total):
        v = order[i]
        p = link[v]
        f[v] = f[p] + (length[v] - length[p]) * count[v]
    print("\n".join(str(f[v]) for v in reversed(where)))


main()
