N = int(input())
A = [0] + list(map(int, input().split()))
where = [0] * (N + 1)
for i in range(1, N + 1):
    where[A[i]] = i
ans = []
for i in range(1, N + 1):
    j = where[i]
    if i != j:
        ans.append((i, j))
        x = A[i]  # x を場所 j に移す
        A[i], A[j] = i, x
        where[x] = j
print(len(ans))
for i, j in ans:
    print(i, j)
