import sys
from collections import deque


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    queue = deque()  # （始まった列、個数）
    total = 0
    ans = 0
    for i in range(N):
        a = data[2 + i]
        if queue and queue[0][0] <= i - K:
            total -= queue.popleft()[1]
        while total > a:
            start, c = queue.popleft()
            if total - c >= a:
                total -= c
            else:
                queue.appendleft((start, c - (total - a)))
                total = a
        if total < a:
            queue.append((i, a - total))
            ans += a - total
            total = a
    print(ans)


main()
