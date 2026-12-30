import sys


def main():
    INF = 1 << 60
    data = list(map(int, sys.stdin.buffer.read().split()))

    def solve(A, L):  # 長さ L の窓の最小コスト
        N = len(A)
        best = INF
        # 左へのばす：(左はしの日を払う/無料) × (区切りの隣の日を払う/無料) の最小
        paid = [INF] * N  # 区切りの隣が払う日で、左はしが i（払う日）
        free = [INF] * N  # 区切りの隣が無料の日
        for end in range(L - 1, N, L):  # 区切りは end と end + 1 の間
            pp, pf = A[end], INF  # (左はし、隣) = (払う、払う), (払う、無料)
            fp, ff = INF, 0  # (無料、払う), (無料、無料)
            paid[end] = pp
            for i in range(end - 1, end - L, -1):
                a = A[i]
                pp, fp = (pp if pp < fp else fp) + a, pp
                pf, ff = (pf if pf < ff else ff) + a, pf
                paid[i], free[i] = pp, pf
            if pp < best:  # かたまりとちょうど同じ窓
                best = pp
            # 右へのばしながら、窓を合わせる
            pp = pf = fp = ff = INF
            for i in range(end + 1, min(end + L, N)):
                a = A[i]
                if i == end + 1:
                    pp, ff = a, 0
                else:
                    pp, fp = (pp if pp < fp else fp) + a, pp
                    pf, ff = (pf if pf < ff else ff) + a, pf
                l = i - L + 1
                x = paid[l] + (pp if pp < pf else pf)
                if x < best:
                    best = x
                x = free[l] + pp
                if x < best:
                    best = x
        return best

    p = 1
    out = []
    for _ in range(data[0]):
        N, K = data[p], data[p + 1]
        A = data[p + 2:p + 2 + N]
        p += 2 + N
        ans = solve(A, K)
        if K < N:
            ans = min(ans, solve(A, K + 1))
        out.append(ans)
    print("\n".join(map(str, out)))


main()
