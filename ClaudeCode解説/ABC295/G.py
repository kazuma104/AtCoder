import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    above = [0, 0] + data[1:N]  # 木での親
    top = list(range(N + 1))

    def find(v):
        while top[v] != v:
            top[v] = top[top[v]]
            v = top[v]
        return v

    out = []
    pos = N + 1
    for _ in range(data[N]):
        if data[pos] == 1:
            u, v = find(data[pos + 1]), find(data[pos + 2])
            while u != v:
                top[u] = above[u]
                u = find(u)
            pos += 3
        else:
            out.append(find(data[pos + 1]))
            pos += 2
    print("\n".join(map(str, out)))


main()
