import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    H = data[2:2 + N]
    queries = [[] for _ in range(N)]
    for q in range(Q):
        l, r = data[2 + N + 2 * q] - 1, data[3 + N + 2 * q] - 1
        queries[l].append((r, q))
    ans = [0] * Q
    stack = []
    for i in range(N - 1, -1, -1):
        for r, q in queries[i]:
            low, high = 0, len(stack)  # stack[low-1] > r、stack[high] <= r
            while low < high:
                m = (low + high) // 2
                if stack[m] > r:
                    low = m + 1
                else:
                    high = m
            ans[q] = low
        while stack and H[stack[-1]] < H[i]:
            stack.pop()
        stack.append(i)
    print("\n".join(map(str, ans)))


main()
