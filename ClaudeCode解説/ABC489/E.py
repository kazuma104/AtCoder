import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    top = 3 * M + 1
    add = [[] for _ in range(2 * M + 1)]  # a ごとの b
    ask = [[] for _ in range(2 * M + 1)]
    for i in range(2, 2 + 2 * N, 2):
        s, l = data[i], data[i + 1]
        add[s].append(s + l)
        add[s + M].append(s + M + l)
        ask[s + l].append(s + M)
    bit = [0] * (top + 1)
    added = 0
    ans = 0
    for a in range(1, 2 * M + 1):
        for b in add[a]:
            added += 1
            while b <= top:
                bit[b] += 1
                b += b & -b
        for c in ask[a]:
            ans += added
            c -= 1  # c - 1 以下の b の個数を引く
            while c:
                ans -= bit[c]
                c &= c - 1
    print(ans // 2)


main()
