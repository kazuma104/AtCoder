import sys


def main():
    data = sys.stdin.buffer.read().split()
    N, Q = int(data[0]), int(data[1])
    S = data[2]
    same = [0] * (N + 1)  # 場所 1 〜 N-1
    bit = [0] * (N + 1)
    for i in range(1, N):
        same[i] = 1 if S[i - 1] == S[i] else 0
    for i in range(1, N + 1):
        bit[i] += same[i]
        j = i + (i & -i)
        if j <= N:
            bit[j] += bit[i]
    out = []
    for q in range(3, 3 + 3 * Q, 3):
        l, r = int(data[q + 1]), int(data[q + 2])
        if data[q] == b"1":
            for i in (l - 1, r):
                if 1 <= i < N:
                    x = 1 - 2 * same[i]
                    same[i] += x
                    while i <= N:
                        bit[i] += x
                        i += i & -i
        else:
            s = 0
            i = r - 1
            while i:
                s += bit[i]
                i &= i - 1
            i = l - 1
            while i:
                s -= bit[i]
                i &= i - 1
            out.append("Yes" if s == 0 else "No")
    print("\n".join(out))


main()
