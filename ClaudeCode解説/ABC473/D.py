import sys


def main():
    N, K = map(int, input().split())
    possible = [None] * (N + 2)
    row = [False] * (K + 1)
    row[0] = True
    possible[N + 1] = row
    for i in range(N, 0, -1):
        row = row[:]
        for r in range(i, K + 1):
            if row[r - i]:
                row[r] = True
        possible[i] = row
    out = []
    A = [""] * N

    def search(i, r):  # A_i を決める。残りは r
        if i == N:
            A[N - 1] = str(r // N)
            out.append(" ".join(A))
            return
        ok = possible[i + 1]
        for a in range(r // i + 1):
            if ok[r - a * i]:
                A[i - 1] = str(a)
                search(i + 1, r - a * i)

    search(1, K)
    sys.stdout.write("\n".join(out) + "\n")


main()
