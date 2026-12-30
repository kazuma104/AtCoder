import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    lines = sorted(zip(data[3::2], data[2::2]))  # (右はし、左はし)
    L = [l for r, l in lines]
    R = [r for r, l in lines]

    def possible(d):
        limit = -1
        count = 0
        for l, r in zip(L, R):
            if l >= limit:
                count += 1
                limit = r + d
        return count >= K

    if not possible(1):
        print(-1)
        return
    low, high = 1, 10**9 + 1
    while high - low > 1:
        d = (low + high) // 2
        if possible(d):
            low = d
        else:
            high = d
    print(low)


main()
