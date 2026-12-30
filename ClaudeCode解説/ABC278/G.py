import sys


def main():
    N, L, R = map(int, input().split())

    def play(x, y):  # 取って、相手の手を受け取る
        print(x, y, flush=True)
        a, b = map(int, input().split())
        if a <= 0:  # 終わり
            sys.exit()
        return a, b

    if L < R:
        size = L if (N - L) % 2 == 0 else L + 1
        print("First")
        a, b = play((N - size) // 2 + 1, size)
        while True:
            a, b = play(N + 2 - a - b, b)  # 左右反対の場所

    # いつも L 枚を取るとき
    g = [0] * (N + 1)
    for n in range(L, N + 1):
        exist = {g[i] ^ g[n - L - i] for i in range((n - L) // 2 + 1)}
        while g[n] in exist:
            g[n] += 1
    segments = [(1, N)]  # 残っているかたまり（始まり、枚数）

    def take(a):  # a から L 枚を取った後のかたまりを作る
        for k, (s, n) in enumerate(segments):
            if s <= a < s + n:
                segments[k] = (s, a - s)
                segments.append((a + L, s + n - a - L))
                return

    def choose():  # XOR が 0 になる取り方を探す
        total = 0
        for s, n in segments:
            total ^= g[n]
        for s, n in segments:
            for i in range(n - L + 1):
                if g[i] ^ g[n - L - i] ^ g[n] == total:
                    return s + i

    if g[N] == 0:
        print("Second", flush=True)
        a, b = map(int, input().split())
        if a <= 0:
            return
        take(a)
    else:
        print("First")
    while True:
        x = choose()
        take(x)
        a, b = play(x, L)
        take(a)


main()
