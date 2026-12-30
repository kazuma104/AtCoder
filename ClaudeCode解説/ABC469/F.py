import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    top = max(data[1:])
    exist = bytearray(top + 1)
    for a in data[1:]:
        exist[a] = 1
    parent = list(range(top + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    ans = 0
    for g in range(top, 0, -1):
        first = 0  # 1 つ目の倍数のグループ
        for x in range(g, top + 1, g):
            if exist[x]:
                y = find(x)
                if first == 0:
                    first = y
                elif first != y:
                    parent[y] = first
                    ans += g
    print(ans)


main()
