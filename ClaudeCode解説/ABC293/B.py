N = int(input())
A = list(map(int, input().split()))
called = [False] * N
for i in range(N):
    if not called[i]:
        called[A[i] - 1] = True
ans = [i + 1 for i in range(N) if not called[i]]
print(len(ans))
print(*ans)
