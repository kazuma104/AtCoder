N, K, T = map(int, input().split())
A = sorted(map(int, input().split()))
end = 0
ans = 0
for a in A:
    if a > T:
        break
    if a > end:
        ans += (a - end + K - 1) // K
    end = a + K
if end < T:
    ans += (T - end + K - 1) // K
print(ans)
