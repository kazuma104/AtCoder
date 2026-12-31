import sys


def main():
    data = sys.stdin.read().split()
    H, W = int(data[0]), int(data[1])
    S = [[c == "." for c in row] for row in data[2:]]
    if H > W:
        S = [list(row) for row in zip(*S)]
        H, W = W, H
    S = [[int(c) for c in row[::-1]] for row in S]  # 右から見るので、逆にしておく
    ans = 1
    for t in range(H):
        top = S[t]
        have = [0] * W  # t 〜 b に白がある列か
        for b in range(t, H):
            bottom = S[b]
            n = x = y = 0
            for j in range(W):
                w = bottom[j]
                h = have[j] | w
                have[j] = h
                n += h
                x += (n - x) * top[j]  # 行 t が白なら x = n
                y += (n - y) * w  # 行 b が白なら y = n
                d = x - y
                ans += h * (y + (d & d >> 63))  # min(x, y)
    print(ans)


main()
