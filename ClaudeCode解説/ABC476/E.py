import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    P = data[2:2 + N]
    size = 1 << (N - 1).bit_length()
    small = [N + 1] * (2 * size)
    big = [0] * (2 * size)
    place = [0] * (N + 2)
    for i, x in enumerate(P):
        small[size + i] = big[size + i] = x
        place[x] = size + i
    for v in range(size - 1, 0, -1):
        small[v] = min(small[2 * v], small[2 * v + 1])
        big[v] = max(big[2 * v], big[2 * v + 1])

    def write(v, x):
        small[v] = big[v] = x
        place[x] = v
        v >>= 1
        while v:
            a, b = small[2 * v], small[2 * v + 1]
            small[v] = a if a < b else b
            a, b = big[2 * v], big[2 * v + 1]
            big[v] = a if a > b else b
            v >>= 1

    for q in range(2 + N, 2 + N + 2 * M, 2):
        l, r = data[q] - 1 + size, data[q + 1] + size
        x, y = N + 1, 0
        while l < r:
            if l & 1:
                if small[l] < x:
                    x = small[l]
                if big[l] > y:
                    y = big[l]
                l += 1
            if r & 1:
                r -= 1
                if small[r] < x:
                    x = small[r]
                if big[r] > y:
                    y = big[r]
            l >>= 1
            r >>= 1
        i, j = place[x], place[y]
        write(i, y)
        write(j, x)
    print(*small[size:size + N])


main()
