import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    out = []
    for q in range(1, len(data), 3):
        N, x, K = data[q], data[q + 1], data[q + 2]

        def below(v, k):  # v から下へちょうど k 進んだ頂点の個数
            if k > 60:
                return 0
            left = v << k
            if left > N:
                return 0
            return min(N, left + (1 << k) - 1) - left + 1

        ans = below(x, K)
        while x > 1 and K > 0:
            K -= 1  # 1 つ登る
            if K == 0:
                ans += 1
            else:
                ans += below(x ^ 1, K - 1)
            x >>= 1
        out.append(ans)
    print("\n".join(map(str, out)))


main()
