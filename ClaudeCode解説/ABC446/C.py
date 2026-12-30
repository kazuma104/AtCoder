import sys
from collections import deque


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N, D = data[p], data[p + 1]
        A = data[p + 2:p + 2 + N]
        B = data[p + 2 + N:p + 2 + 2 * N]
        p += 2 + 2 * N
        eggs = deque()
        for i in range(N):
            eggs.append([i, A[i]])
            use = B[i]
            while use > 0:
                k = min(use, eggs[0][1])
                use -= k
                eggs[0][1] -= k
                if eggs[0][1] == 0:
                    eggs.popleft()
            while eggs and eggs[0][0] <= i - D:
                eggs.popleft()
        print(sum(c for d, c in eggs))


main()
