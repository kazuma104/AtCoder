import sys
from bisect import bisect_left, bisect_right


def lengths(A):
    tails = []
    result = []
    for a in A:
        k = bisect_left(tails, a)
        if k == len(tails):
            tails.append(a)
        else:
            tails[k] = a
        result.append(k + 1)
    return result


def main():
    N = int(sys.stdin.readline())
    A = list(map(int, sys.stdin.readline().split()))
    left = lengths(A)
    right = lengths([-a for a in reversed(A)])[::-1]
    ans = 1
    if N >= 2:
        ans = 1 + max(max(left[:-1]), max(right[1:]))
    values = sorted(set(A))
    M = len(values)
    bit = [0] * (M + 1)
    for r in range(2, N):
        l = r - 2  # 新しく使えるようになった l
        i = bisect_left(values, A[l]) + 1
        while i <= M:
            if bit[i] < left[l]:
                bit[i] = left[l]
            i += i & -i
        i = bisect_right(values, A[r] - 2)
        best = 0
        while i:
            if bit[i] > best:
                best = bit[i]
            i &= i - 1
        if best and best + 1 + right[r] > ans:
            ans = best + 1 + right[r]
    print(ans)


main()
