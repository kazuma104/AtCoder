import sys
from heapq import heapify, heappop, heappush


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = [0] + data[2:2 + 2 * N:2]
    B = [0] + data[3:3 + 2 * N:2]
    V = 1 << 20
    count = [0] * (V + 1)
    total = [0] * (V + 1)
    for a in A[1:]:
        count[a] += 1
        total[a] += a
    for i in range(1, V + 1):
        j = i + (i & -i)
        if j <= V:
            count[j] += count[i]
            total[j] += total[i]
    twos = [(A[i], i) for i in range(1, N + 1) if B[i] == 2]  # 小さい順
    ones = [(-A[i], i) for i in range(1, N + 1) if B[i] == 1]  # 大きい順
    heapify(twos)
    heapify(ones)
    c = len(twos)
    everything = sum(A)
    out = []
    for q in range(2 + 2 * N, 2 + 2 * N + 3 * Q, 3):
        w, x, y = data[q], data[q + 1], data[q + 2]
        a = A[w]
        everything += x - a
        i = a
        while i <= V:
            count[i] -= 1
            total[i] -= a
            i += i & -i
        i = x
        while i <= V:
            count[i] += 1
            total[i] += x
            i += i & -i
        c += y - B[w]
        A[w], B[w] = x, y
        if y == 2:
            heappush(twos, (x, w))
        else:
            heappush(ones, (-x, w))
        # 小さい方から N - c 個の合計を求める
        rest = N - c
        small = 0
        pos = 0
        step = V
        while step:
            j = pos + step
            if j <= V and count[j] <= rest:
                pos = j
                rest -= count[j]
                small += total[j]
            step >>= 1
        small += rest * (pos + 1)
        ans = 2 * everything - small
        if c > 0:
            while B[twos[0][1]] != 2 or A[twos[0][1]] != twos[0][0]:
                heappop(twos)
            loss = twos[0][0]
            if c < N:
                while B[ones[0][1]] != 1 or A[ones[0][1]] != -ones[0][0]:
                    heappop(ones)
                loss += ones[0][0]
            if loss > 0:
                ans -= loss
        out.append(ans)
    print("\n".join(map(str, out)))


main()
