import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    L = data[2::2]
    R = [r + 1 for r in data[3::2]]
    points = sorted(set(L + R))
    index = {x: i for i, x in enumerate(points)}
    parent = list(range(len(points)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    white = N
    out = []
    for l, r in zip(L, R):
        end = index[r]
        i = find(index[l])
        while i < end:
            white -= points[i + 1] - points[i]
            parent[i] = i + 1
            i = find(i)
        out.append(white)
    print("\n".join(map(str, out)))


main()
