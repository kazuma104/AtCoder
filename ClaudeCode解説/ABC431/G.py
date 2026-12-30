import sys
from bisect import bisect_left


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    first = [0] * (N + 2)  # first[v] = 値が v より小さいものの個数
    for a in A:
        first[a + 1] += 1
    for v in range(1, N + 2):
        first[v] += first[v - 1]
    # 値の小さい順。同じ値なら、order1 は右から、order2 は左から
    order1 = sorted(range(N - 1, -1, -1), key=A.__getitem__)
    order2 = sorted(range(N), key=A.__getitem__)
    rank1, rank2 = [0] * N, [0] * N
    for i in range(N):
        rank1[order1[i]] = i + 1
        rank2[order2[i]] = i + 1

    def add(bit, i):
        while i <= N:
            bit[i] += 1
            i += i & -i

    def count(bit, i):
        s = 0
        while i:
            s += bit[i]
            i &= i - 1
        return s

    top = 1 << N.bit_length()

    def kth(bit, k):  # k 番目（1 から）のものの番号（0 から）
        i = 0
        step = top
        while step:
            j = i + step
            if j <= N and bit[j] < k:
                i = j
                k -= bit[j]
            step >>= 1
        return i

    bit = [0] * (N + 1)
    less = [0] * N
    upto = [0] * N
    for l in range(N - 1, -1, -1):
        less[l] = count(bit, first[A[l]])
        upto[l] = count(bit, first[A[l] + 1])
        add(bit, rank1[l])
    total1 = [0]  # l の小さい順の累積和
    for l in range(N):
        total1.append(total1[-1] + less[l])
    total3 = [0]  # l の大きい順の累積和
    for l in range(N - 1, -1, -1):
        total3.append(total3[-1] + (N - 1 - l) - upto[l])
    equal = N * (N - 1) // 2 - total1[-1] - total3[-1]
    pair = ""
    for i in range(N - 1):
        a, b = order2[i], order2[i + 1]
        if A[a] == A[b]:
            pair = f"{a + 1} {b + 1}"
            break
    ans = [pair] * Q
    ask = [[] for _ in range(N)]
    for q in range(Q):
        k = data[2 + N + q]
        if k <= total1[-1]:
            i = bisect_left(total1, k)
            ask[i - 1].append((1, k - total1[i - 1], q))
        elif k > total1[-1] + equal:
            k -= total1[-1] + equal
            i = bisect_left(total3, k)
            l = N - i
            ask[l].append((3, k - total3[i - 1] + upto[l], q))
    bit1 = [0] * (N + 1)
    bit2 = [0] * (N + 1)
    for l in range(N - 1, -1, -1):
        for kind, k, q in ask[l]:
            if kind == 1:
                r = order1[kth(bit1, k)]
            else:
                r = order2[kth(bit2, k)]
            ans[q] = f"{l + 1} {r + 1}"
        add(bit1, rank1[l])
        add(bit2, rank2[l])
    print("\n".join(ans))


main()
