import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    X = [0] + data[1:N + 1]
    order = sorted(range(N + 1), key=X.__getitem__)
    INF = 1 << 60
    # N + 1 と N + 2 は、とても遠い所の仮の人
    X += [-INF, INF]
    left = [0] * (N + 3)
    right = [0] * (N + 3)
    before = N + 1
    for v in order:
        left[v] = before
        right[before] = v
        before = v
    right[before] = N + 2
    left[N + 2] = before
    near = [min(X[v] - X[left[v]], X[right[v]] - X[v]) for v in range(N + 1)] + [0, 0]
    total = sum(near)
    ans = []
    for v in range(N, 0, -1):
        ans.append(total)
        l, r = left[v], right[v]
        total -= near[v]
        right[l] = r
        left[r] = l
        for u in (l, r):
            if u <= N:
                d = min(X[u] - X[left[u]], X[right[u]] - X[u])
                total += d - near[u]
                near[u] = d
    print("\n".join(map(str, reversed(ans))))


main()
