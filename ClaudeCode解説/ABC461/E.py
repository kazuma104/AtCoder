import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    last = [[0] * (N + 1), [0] * (N + 1)]  # 行、列を最後に塗った時刻
    bits = [[0] * (Q + 1), [0] * (Q + 1)]
    painted = [0, 0]  # 塗られたことのある行、列の個数
    black = 0
    out = []
    for time in range(1, Q + 1):
        k, x = data[2 * time] - 1, data[2 * time + 1]
        # 前に塗った時刻より後に塗られた、逆の種類の個数
        t = last[k][x]
        n = painted[1 - k]
        bit = bits[1 - k]
        i = t
        while i:
            n -= bit[i]
            i &= i - 1
        if k == 0:
            black += n if t else N
        else:
            black -= n
        bit = bits[k]
        if t:
            while t <= Q:
                bit[t] -= 1
                t += t & -t
        else:
            painted[k] += 1
        last[k][x] = time
        i = time
        while i <= Q:
            bit[i] += 1
            i += i & -i
        out.append(black)
    print("\n".join(map(str, out)))


main()
