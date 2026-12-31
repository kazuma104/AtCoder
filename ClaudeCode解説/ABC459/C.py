import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    height = [0] * (N + 1)
    count = [0] * (Q + 300005)
    removed = 0
    out = []
    for i in range(2, 2 + 2 * Q, 2):
        x = data[i + 1]
        if data[i] == 1:
            height[x] += 1
            count[height[x]] += 1
            if count[removed + 1] == N:
                removed += 1
        else:
            out.append(count[x + removed])
    print("\n".join(map(str, out)))


main()
