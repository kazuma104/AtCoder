import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    need = [[]]
    pos = 1
    for _ in range(N):
        c = data[pos]
        need.append(data[pos + 1:pos + 1 + c])
        pos += 1 + c
    seen = [False] * (N + 1)
    order = []
    stack = [1]
    while stack:
        v = stack.pop()
        if v < 0:  # 必要な本を全部読み終えた
            order.append(-v)
        elif not seen[v]:
            seen[v] = True
            stack.append(-v)
            for u in need[v]:
                if not seen[u]:
                    stack.append(u)
    print(*order[:-1])  # 最後は本 1 自身


main()
