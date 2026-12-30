import sys


def main():
    input = sys.stdin.readline
    H, W = map(int, input().split())
    w = W + 2  # まわりを囲んで 1 列にする
    S = "?" * w + "".join("?" + input().strip() + "?" for _ in range(H)) + "?" * w
    # 0: 入れない、1: 止まる、2: 自由
    kind = [0 if c in "#?" else 2 for c in S]
    for v, c in enumerate(S):
        if c == "#":
            for u in (v + 1, v - 1, v + w, v - w):
                if kind[u] == 2:
                    kind[u] = 1
    mark = [0] * len(S)
    number = 0
    best = 1
    for s in range(len(S)):
        if kind[s] != 2 or mark[s]:
            continue
        number += 1
        mark[s] = number
        queue = [s]
        for v in queue:
            if kind[v] == 2:
                for u in (v + 1, v - 1, v + w, v - w):
                    if kind[u] and mark[u] != number:
                        mark[u] = number
                        queue.append(u)
        if len(queue) > best:
            best = len(queue)
    print(best)


main()
