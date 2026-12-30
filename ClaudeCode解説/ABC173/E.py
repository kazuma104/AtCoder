N, K = map(int, input().split())
A = sorted(map(int, input().split()))
MOD = 10**9 + 7

ans = 1
l, r = 0, N - 1
if K % 2 == 1:
    ans = A[r]
    r -= 1
if ans < 0:  # 全部がマイナス
    for a in A[N - K:N - 1]:
        ans = ans * a % MOD
else:
    for _ in range(K // 2):
        left = A[l] * A[l + 1]
        right = A[r] * A[r - 1]
        if left > right:
            ans = ans * left % MOD
            l += 2
        else:
            ans = ans * right % MOD
            r -= 2
print(ans % MOD)
