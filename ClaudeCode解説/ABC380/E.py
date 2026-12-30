import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    parent = list(range(N + 2))
    left = list(range(N + 2))
    right = list(range(N + 2))
    color = list(range(N + 2))  # 0 と N+1 は、使わない色にしておく
    count = [1] * (N + 2)

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    out = []
    p = 2
    for _ in range(Q):
        if data[p] == 2:
            out.append(count[data[p + 1]])
            p += 2
            continue
        v, c = find(data[p + 1]), data[p + 2]
        p += 3
        size = right[v] - left[v] + 1
        count[color[v]] -= size
        count[c] += size
        color[v] = c
        a = find(left[v] - 1)
        if color[a] == c:
            parent[a] = v
            left[v] = left[a]
        b = find(right[v] + 1)
        if color[b] == c:
            parent[b] = v
            right[v] = right[b]
    print("\n".join(map(str, out)))


main()
