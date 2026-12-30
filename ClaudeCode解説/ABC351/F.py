import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, A = data[0], data[1:]
    number = {a: i + 1 for i, a in enumerate(sorted(set(A)))}
    M = len(number)
    count = [0] * (M + 1)
    total = [0] * (M + 1)
    ans = 0
    for a in A:
        k = number[a]
        c = s = 0
        i = k - 1
        while i:
            c += count[i]
            s += total[i]
            i &= i - 1
        ans += c * a - s
        i = k
        while i <= M:
            count[i] += 1
            total[i] += a
            i += i & -i
    print(ans)


main()
