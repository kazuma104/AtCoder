import sys


def solve(N, M, A, B, X, R):
    def geometric(r, k):  # 1 + r + ... + r^(k-1)
        total, power = 0, 1  # 長さ n の和と、r^n
        for bit in bin(k)[2:]:
            total = total * (1 + power) % R
            power = power * power % R
            if bit == "1":
                total = (total * r + 1) % R
                power = power * r % R
        return total

    y, n, ans = B, N, 0

    def run(level):  # 同じ種類の動きを、できるだけ続ける。1 回もできなければ False
        nonlocal y, n, ans
        a, b, up, down, long_up, long_down = level
        if y < b:
            if n < long_up:
                return False
            k = n // long_up
            if a > 0:
                k = min(k, (b - y + a - 1) // a)
            ans += pow(X, y, R) * up % R * geometric(pow(X, a, R), k)
            y += k * a
            n -= k * long_up
        else:
            if n < long_down:
                return False
            k = n // long_down
            if b > 0:
                k = min(k, (y - b) // b + 1)
            y -= k * b
            ans += pow(X, y + b, R) * down % R * geometric(pow(X, b, R), k)
            n -= k * long_down
        return True

    # (上がる量, 下がる量, 上りの重み, 下りの重み, 上りの長さ, 下りの長さ)
    a, b, up, down, long_up, long_down = A, M - A, 1 % R, 1 % R, 1, 1
    levels = []
    while True:
        level = (a, b, up, down, long_up, long_down)
        levels.append(level)
        if a == 0 or b == 0:
            break
        if a < b:
            k = b // a
            down = (up * geometric(pow(X, a, R), k) + pow(X, a * k, R) * down) % R
            long_down += k * long_up
            b -= k * a
        else:
            k = a // b
            up = (up + down * pow(X, a - (k - 1) * b, R) * geometric(pow(X, b, R), k)) % R
            long_up += k * long_down
            a -= k * b
        ok = True
        while ok and y >= a + b:  # 小さい範囲に入るまで進む
            ok = run(level)
        if not ok:
            break
    for level in reversed(levels):
        while n > 0 and run(level):
            pass
    return ans % R


data = list(map(int, sys.stdin.buffer.read().split()))
for i in range(1, len(data), 6):
    print(solve(*data[i:i + 6]))
