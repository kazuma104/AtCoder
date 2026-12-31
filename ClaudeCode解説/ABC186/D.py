N = int(input())
A = sorted(map(int, input().split()))
ans = 0
total = 0  # 前の数の合計
for i, a in enumerate(A):
    ans += a * i - total
    total += a
print(ans)
