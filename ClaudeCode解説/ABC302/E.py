import sys
input = sys.stdin.readline


def main():
    N, Q = map(int, input().split())
    near = [set() for _ in range(N + 1)]
    alone = N
    out = []
    for _ in range(Q):
        query = list(map(int, input().split()))
        if query[0] == 1:
            _, u, v = query
            alone -= (not near[u]) + (not near[v])
            near[u].add(v)
            near[v].add(u)
        else:
            v = query[1]
            for u in near[v]:
                near[u].discard(v)
                if not near[u]:
                    alone += 1
            if near[v]:
                alone += 1
            near[v] = set()
        out.append(alone)
    print("\n".join(map(str, out)))


main()
