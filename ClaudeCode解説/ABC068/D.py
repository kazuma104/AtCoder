K = int(input())
N = 50
q, r = divmod(K, N)

a = []
for i in range(N):
    if i < r:
        a.append(49 + q + N - (r - 1))  # 1回選ばれ、r-1 回は選ばれない
    else:
        a.append(49 + q - r)
print(N)
print(*a)
