import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    S, T = data[1:N + 1], data[N + 1:]
    by_s = sorted(range(N), key=S.__getitem__)
    by_t = sorted(range(N), key=T.__getitem__)
    rank = [0] * N  # T での順番
    for k, i in enumerate(by_t):
        rank[i] = k
    ans = 0
    bit = [0] * (N + 1)
    for k, i in enumerate(by_s):
        r = rank[i]
        ans += abs((S[i] - k) - (T[i] - r))
        # 前に見た k 人のうち、T での順番が自分より後の人
        ans += k
        j = r + 1
        while j:
            ans -= bit[j]
            j &= j - 1
        j = r + 1
        while j <= N:
            bit[j] += 1
            j += j & -j
    print(ans)


main()
