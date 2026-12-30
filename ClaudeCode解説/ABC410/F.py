import sys


def main():
    data = sys.stdin.read().split()
    p = 1
    count = [0] * 600005
    base = 300002
    out = []
    for _ in range(int(data[0])):
        H, W = int(data[p]), int(data[p + 1])
        S = data[p + 2:p + 2 + H]
        p += 2 + H
        if H > W:  # 行の方を短くする
            S = ["".join(column) for column in zip(*S)]
            H, W = W, H
        A = [[1 if c == "#" else -1 for c in row] for row in S]
        ans = 0
        for u in range(H):
            column = [0] * W
            for d in range(u, H):
                row = A[d]
                count[base] = 1
                s = base
                for j in range(W):
                    x = column[j] + row[j]
                    column[j] = x
                    s += x
                    ans += count[s]
                    count[s] += 1
                s = base
                count[s] = 0
                for x in column:
                    s += x
                    count[s] = 0
        out.append(ans)
    print("\n".join(map(str, out)))


main()
