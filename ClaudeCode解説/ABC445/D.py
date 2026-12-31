import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, N = data[0], data[1], data[2]
    h, w = data[3::2], data[4::2]
    tall = sorted(range(N), key=h.__getitem__)  # 最後が一番大きい
    wide = sorted(range(N), key=w.__getitem__)
    used = [False] * N
    ans = [""] * N
    x, y = 1, 1  # 残りの部分の、左上の場所
    for _ in range(N):
        while used[tall[-1]]:
            tall.pop()
        i = tall[-1]
        if h[i] == H:
            ans[i] = f"{x} {y}"
            y += w[i]
            W -= w[i]
        else:
            while used[wide[-1]]:
                wide.pop()
            i = wide[-1]
            ans[i] = f"{x} {y}"
            x += h[i]
            H -= h[i]
        used[i] = True
    print("\n".join(ans))


main()
