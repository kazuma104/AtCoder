import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    parents = [list(range(N + 1)) for _ in range(10)]
    total = 10 * (N - 1)
    out = []
    for q in range(N - 1 + Q):
        a, b, w = data[2 + 3 * q:5 + 3 * q]
        for k in range(w, 10):
            parent = parents[k]
            x, y = a, b
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            while parent[y] != y:
                parent[y] = parent[parent[y]]
                y = parent[y]
            if x == y:  # これより大きい k でも、もうつながっている
                break
            parent[x] = y
            total -= 1
        if q >= N - 1:
            out.append(total)
    print("\n".join(map(str, out)))


main()
