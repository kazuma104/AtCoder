import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N, K, X = data[p:p + 3]
        A = [float(a) for a in data[p + 3:p + 3 + N]]  # まとまりの長さ
        C = [1] * N  # まとまりの本数
        p += 3 + N
        while True:
            half = max(A) / 2
            need = 0
            for i in range(N):
                if A[i] > half:
                    need += C[i]
            if need > K:
                break
            K -= need
            for i in range(N):
                if A[i] > half:
                    A[i] /= 2
                    C[i] *= 2
        last = []
        for a, c in sorted(zip(A, C), reverse=True):
            k = min(c, K)  # このまとまりから、あと k 本切る
            K -= k
            last.append((a, c - k))
            last.append((a / 2, 2 * k))
        last.sort(reverse=True)
        for a, c in last:
            X -= c
            if X <= 0:
                out.append(a)
                break
    print("\n".join(map(str, out)))


main()
