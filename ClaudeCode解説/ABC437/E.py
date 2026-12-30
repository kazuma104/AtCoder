import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    node = [0] * (N + 1)  # 番号 -> 頂点
    number = {}
    names = [[]]  # 頂点 -> そこに来た番号
    children = []  # (y, 親, 頂点)
    for i in range(1, N + 1):
        p, y = node[data[2 * i - 1]], data[2 * i]
        key = p << 30 | y
        v = number.get(key, -1)
        if v < 0:
            v = number[key] = len(names)
            names.append([])
            children.append((y, p, v))
        node[i] = v
        names[v].append(i)
    go = [[] for _ in names]
    children.sort(reverse=True)  # スタックに積むので、大きい順
    for y, p, v in children:
        go[p].append(v)
    ans = []
    stack = [0]
    while stack:
        v = stack.pop()
        ans += names[v]
        stack += go[v]
    print(*ans)


main()
