N = int(input())
C = [0] + list(map(int, input().split()))
A = [0] + list(map(int, input().split()))
ans = 0
reach = N  # 運んでいる豆が置ける、一番左の場所（N なら、運んでいない）
best = N
for i in range(N - 1, 0, -1):
    if reach < N:
        best = min(best, i - C[i])
    if A[i]:
        ans += 1
        reach = best = i - C[i]
    elif i == reach:
        ans += 1
        reach = best
print(ans)
