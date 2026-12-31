def main():
    N, M, C = map(int, input().split())
    A = sorted(map(int, input().split()))
    B = A + [a + M for a in A]
    last = [2 * N - 1] * (2 * N)  # 同じ場所にいる、最後の人の番号
    for i in range(2 * N - 2, -1, -1):
        last[i] = i if B[i] != B[i + 1] else last[i + 1]
    ans = 0
    for k in range(N):
        before = A[k - 1] if k > 0 else A[-1] - M
        if A[k] != before:
            ans += (A[k] - before) * (last[k + C - 1] - k + 1)
    print(ans)


main()
