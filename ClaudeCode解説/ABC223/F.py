import sys


def main():
    data = sys.stdin.read().split()
    N, Q = int(data[0]), int(data[1])
    S = [1 if c == "(" else -1 for c in data[2]]
    SIZE = 1
    while SIZE < N:
        SIZE *= 2
    total = [0] * (2 * SIZE)
    low = [0] * (2 * SIZE)

    def merge(i):
        l, r = 2 * i, 2 * i + 1
        total[i] = total[l] + total[r]
        low[i] = min(low[l], total[l] + low[r])

    def put(i, x):
        i += SIZE
        total[i] = x
        low[i] = min(0, x)
        while i > 1:
            i //= 2
            merge(i)

    for i, x in enumerate(S):
        total[SIZE + i] = x
        low[SIZE + i] = min(0, x)
    for i in range(SIZE - 1, 0, -1):
        merge(i)

    out = []
    for i in range(3, 3 + 3 * Q, 3):
        l, r = int(data[i + 1]) - 1, int(data[i + 2]) - 1
        if data[i] == "1":
            if S[l] != S[r]:
                S[l], S[r] = S[r], S[l]
                put(l, S[l])
                put(r, S[r])
        else:
            a, b = l + SIZE, r + 1 + SIZE
            left_total = left_low = 0  # 左側から集めた分
            right_total = right_low = 0  # 右側から集めた分
            while a < b:
                if a & 1:
                    left_low = min(left_low, left_total + low[a])
                    left_total += total[a]
                    a += 1
                if b & 1:
                    b -= 1
                    right_low = min(low[b], total[b] + right_low)
                    right_total += total[b]
                a //= 2
                b //= 2
            ok = left_total + right_total == 0 and min(left_low, left_total + right_low) == 0
            out.append("Yes" if ok else "No")
    print("\n".join(out))


main()
