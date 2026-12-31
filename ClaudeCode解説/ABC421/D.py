import sys


def main():
    data = sys.stdin.read().split()
    r = int(data[2]) - int(data[0])
    c = int(data[3]) - int(data[1])
    M, L = int(data[5]), int(data[6])
    move = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
    S = [(move[data[i]], int(data[i + 1])) for i in range(7, 7 + 2 * M, 2)]
    T = [(move[data[i]], int(data[i + 1])) for i in range(7 + 2 * M, 7 + 2 * (M + L), 2)]
    ans = 0
    i = j = 0
    a, b = S[0][1], T[0][1]  # 今のかたまりの残り
    while True:
        n = min(a, b)
        (x, y), (u, v) = S[i][0], T[j][0]
        dr, dc = u - x, v - y
        if dr == 0 and dc == 0:
            if r == 0 and c == 0:
                ans += n
        else:
            k = -r // dr if dr else -c // dc
            if 1 <= k <= n and r + k * dr == 0 and c + k * dc == 0:
                ans += 1
        r += n * dr
        c += n * dc
        a -= n
        b -= n
        if a == 0:
            i += 1
            if i == M:
                break
            a = S[i][1]
        if b == 0:
            j += 1
            b = T[j][1]
    print(ans)


main()
