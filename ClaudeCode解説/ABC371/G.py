import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    P = [p - 1 for p in data[1:1 + N]]
    A = data[1 + N:]
    known = {}  # 素数 p -> (p^k, t を p^k で割った余り)
    done = [False] * N
    ans = [0] * N
    for i in range(N):
        if done[i]:
            continue
        cycle = []
        v = i
        while not done[v]:
            done[v] = True
            cycle.append(v)
            v = P[v]
        L = len(cycle)
        # L を素数のべきに分ける
        parts = []
        x, p = L, 2
        while p * p <= x:
            if x % p == 0:
                q = 1
                while x % p == 0:
                    x //= p
                    q *= p
                parts.append((p, q))
            p += 1
        if x > 1:
            parts.append((x, x))
        # 今までの条件に合う回し方の中で、最小の値を選ぶ
        conditions = []
        for p, q in parts:
            if p in known:
                k, r = known[p]
                m = min(k, q)
                conditions.append((m, r % m))
        best, shift = N + 1, 0
        for s in range(L):
            a = A[cycle[s]]
            if a < best:
                for m, r in conditions:
                    if s % m != r:
                        break
                else:
                    best, shift = a, s
        for p, q in parts:
            if p not in known or known[p][0] < q:
                known[p] = (q, shift % q)
        for j in range(L):
            ans[cycle[j]] = A[cycle[(j + shift) % L]]
    print(*ans)


main()
