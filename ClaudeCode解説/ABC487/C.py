import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, A = data[0], data[1:]
    dist = [0] * (N * N)
    dist[0] = 1
    queue = [0]
    for v in queue:
        i, j = divmod(v, N)
        a = A[v]
        odd = (i + j) % 2 == 0
        for u, ok in ((v - N, i > 0), (v + N, i < N - 1), (v - 1, j > 0), (v + 1, j < N - 1)):
            if ok and dist[u] == 0 and (A[u] < a if odd else A[u] > a):
                dist[u] = dist[v] + 1
                queue.append(u)
    print(dist[-1] if dist[-1] else -1)


main()
