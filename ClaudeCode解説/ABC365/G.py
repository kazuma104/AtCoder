import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    T = data[2:2 + 2 * M:2]
    P = data[3:3 + 2 * M:2]
    times = [[] for _ in range(N + 1)]
    sign = []  # 入ったら -1、出たら +1
    for t, p in zip(T, P):
        sign.append(1 if len(times[p]) % 2 else -1)
        times[p].append(t)
    Q = data[2 + 2 * M]
    A = data[3 + 2 * M::2]
    B = data[4 + 2 * M::2]
    groups = [{} for _ in range(N + 1)]  # 記録の多い方の人ごとに、相手 -> 時間
    for i in range(Q):
        a, b = A[i], B[i]
        if len(times[a]) < len(times[b]):
            A[i], B[i] = a, b = b, a
        groups[a][b] = 0
    for h in range(1, N + 1):
        if not groups[h]:
            continue
        group = groups[h]
        X = times[h]
        if len(X) >= 300:
            result = [0] * (N + 1)
            c = 0
            inside = False
            last = 0
            for i in range(M):
                t = T[i]
                if inside:
                    c += t - last
                last = t
                p = P[i]
                result[p] += sign[i] * c
                if p == h:
                    inside = not inside
            for p in group:
                group[p] = result[p]
        else:
            n = len(X)
            for p in group:
                Y = times[p]
                m = len(Y)
                i = j = 0
                total = 0
                while i < n and j < m:
                    l = X[i] if X[i] > Y[j] else Y[j]
                    a, b = X[i + 1], Y[j + 1]
                    if a < b:
                        if a > l:
                            total += a - l
                        i += 2
                    else:
                        if b > l:
                            total += b - l
                        j += 2
                group[p] = total
    print("\n".join(str(groups[A[i]][B[i]]) for i in range(Q)))


main()
