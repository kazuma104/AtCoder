import sys


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    S = data[1]
    Q = int(data[2])
    size = 1 << (N - 1).bit_length()
    s = [0] * (2 * size)
    low = [0] * (2 * size)
    for i in range(N):
        if S[i] == "A":
            s[size + i] = 1
        else:
            s[size + i] = low[size + i] = -1
    for v in range(size - 1, 0, -1):
        l = 2 * v
        s[v] = s[l] + s[l + 1]
        low[v] = min(low[l], s[l] + low[l + 1])
    out = []
    for q in range(3, 3 + 3 * Q, 3):
        if data[q] == "1":
            v = size + int(data[q + 1]) - 1
            if data[q + 2] == "A":
                s[v], low[v] = 1, 0
            else:
                s[v] = low[v] = -1
            v >>= 1
            while v:
                l = 2 * v
                x = s[l]
                s[v] = x + s[l + 1]
                a, b = low[l], x + low[l + 1]
                low[v] = a if a < b else b
                v >>= 1
        else:
            l, r = size + int(data[q + 1]) - 1, size + int(data[q + 2])
            total = lowest = 0  # 左側の合計と最小
            right = 0  # 右側（まだ左とつないでいない部分）の最小
            while l < r:
                if l & 1:
                    x = total + low[l]
                    if x < lowest:
                        lowest = x
                    total += s[l]
                    l += 1
                if r & 1:
                    r -= 1
                    x = s[r] + right
                    right = low[r] if low[r] < x else x
                l >>= 1
                r >>= 1
            out.append("Yes" if min(lowest, total + right) >= 0 else "No")
    print("\n".join(out))


main()
