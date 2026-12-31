import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = [0] + data[1:1 + N]
    Q = data[1 + N]
    L = [0] + data[2 + N::3]
    R = [0] + data[3 + N::3]
    K = [0] + data[4 + N::3]
    start = [[] for _ in range(N + 2)]
    for q in range(1, Q + 1):
        start[L[q]].append(q)
        start[R[q] + 1].append(-q)  # マイナスは「取り除く」
    bit = [0] * (Q + 1)
    top = 1 << Q.bit_length()
    sold = [[] for _ in range(Q + 1)]  # その注文で売り切れる商品
    ans = [0] * (Q + 1)
    for i in range(1, N + 1):
        for q in start[i]:
            k = K[abs(q)]
            if q < 0:
                q, k = -q, -k
            while q <= Q:
                bit[q] += k
                q += q & -q
        rest = A[i]
        pos = 0
        step = top
        while step:  # 合計が A[i] より小さい間、進む
            j = pos + step
            if j <= Q and bit[j] < rest:
                pos = j
                rest -= bit[j]
            step >>= 1
        if pos < Q:
            sold[pos + 1].append(i)
            ans[pos + 1] += rest
    alive = [i & -i for i in range(N + 1)]  # 全部 1 を置いた BIT
    for q in range(1, Q + 1):
        for i in sold[q]:
            while i <= N:
                alive[i] -= 1
                i += i & -i
        c = 0
        i = R[q]
        while i:
            c += alive[i]
            i &= i - 1
        i = L[q] - 1
        while i:
            c -= alive[i]
            i &= i - 1
        ans[q] += c * K[q]
    print("\n".join(map(str, ans[1:])))


main()
