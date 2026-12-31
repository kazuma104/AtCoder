import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, K = data[:3]
    w = W + 2
    number = {}
    for i in range(K):
        number[data[3 + 2 * i] * w + data[4 + 2 * i]] = i
    parent = list(range(K + 2))  # K = 上か右、K + 1 = 左か下

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for i in range(K):
        r, c = data[3 + 2 * i], data[4 + 2 * i]
        near = []
        if r == 1 or c == W:
            near.append(K)
        if c == 1 or r == H:
            near.append(K + 1)
        v = r * w + c
        for u in (v + 1, v + w - 1, v + w, v + w + 1):  # 反対側は、相手から見る
            if u in number:
                near.append(number[u])
        for j in near:
            a, b = find(i), find(j)
            if a != b:
                parent[a] = b
    print("No" if find(K) == find(K + 1) else "Yes")


main()
