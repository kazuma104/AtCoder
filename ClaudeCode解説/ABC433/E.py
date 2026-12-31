import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N, M = data[p], data[p + 1]
        X = data[p + 2:p + 2 + N]
        Y = data[p + 2 + N:p + 2 + N + M]
        p += 2 + N + M
        if len(set(X)) < N or len(set(Y)) < M:
            out.append("No")
            continue
        row = [-1] * (N * M + 1)
        column = [-1] * (N * M + 1)
        for i, x in enumerate(X):
            row[x] = i
        for j, y in enumerate(Y):
            column[y] = j
        rows, columns = [], []  # 開いた行と列
        free = []  # 空いているマス
        A = [0] * (N * M)
        ok = True
        for v in range(N * M, 0, -1):
            i, j = row[v], column[v]
            if i >= 0:
                for y in columns:
                    free.append(i * M + y)
            if j >= 0:
                for x in rows:
                    free.append(x * M + j)
            if i >= 0 and j >= 0:
                free.append(i * M + j)  # 最後に入れたので、次に取り出される
            elif (i >= 0 and not columns) or (j >= 0 and not rows):
                ok = False
                break
            if not free:
                ok = False
                break
            A[free.pop()] = v
            if i >= 0:
                rows.append(i)
            if j >= 0:
                columns.append(j)
        if ok:
            out.append("Yes")
            for i in range(N):
                out.append(" ".join(map(str, A[i * M:i * M + M])))
        else:
            out.append("No")
    print("\n".join(out))


main()
