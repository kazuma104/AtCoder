N = int(input())
A = list(map(int, input().split()))

ans = 0
r = 0
total = 0  # 区間の合計（= XOR）
for l in range(N):
    # 繰り上がりが起きない（共通の桁がない）間、伸ばす
    while r < N and total & A[r] == 0:
        total += A[r]
        r += 1
    ans += r - l
    total -= A[l]
print(ans)
