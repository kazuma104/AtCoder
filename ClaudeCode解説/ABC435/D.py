import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    back = [[] for _ in range(N + 1)]
    for i in range(2, 2 + 2 * M, 2):
        back[data[i + 1]].append(data[i])
    ok = [False] * (N + 1)
    out = []
    for i in range(3 + 2 * M, 3 + 2 * M + 2 * data[2 + 2 * M], 2):
        v = data[i + 1]
        if data[i] == 2:
            out.append("Yes" if ok[v] else "No")
        elif not ok[v]:
            ok[v] = True
            stack = [v]
            while stack:
                x = stack.pop()
                for y in back[x]:
                    if not ok[y]:
                        ok[y] = True
                        stack.append(y)
    print("\n".join(out))


main()
