N = int(input())
C = [int(input()) for _ in range(N)]

ans = 0
for i in range(N):
    # 自分以外で、C[i] の約数が書かれたコインの枚数
    S = sum(1 for j in range(N) if j != i and C[i] % C[j] == 0)
    ans += (S // 2 + 1) / (S + 1)
print(ans)
