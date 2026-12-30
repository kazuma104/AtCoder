import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N = data[p]
        A = data[p + 1:p + 1 + 2 * N]
        p += 1 + 2 * N
        first = [-1] * (N + 1)
        second = [-1] * (N + 1)
        for i, a in enumerate(A):
            if first[a] < 0:
                first[a] = i
            else:
                second[a] = i
        ans = 0
        for i in range(2 * N - 1):
            a, b = A[i], A[i + 1]
            if first[a] == i and first[b] == i + 1 and abs(second[a] - second[b]) == 1:
                if second[a] - first[a] > 1 and second[b] - first[b] > 1:
                    ans += 1
        print(ans)


main()
