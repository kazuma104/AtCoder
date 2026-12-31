N = int(input())
A = list(map(int, input().split()))
ans = [A[0]]
for a in A[1:]:
    while ans[-1] != a:
        ans.append(ans[-1] + (1 if ans[-1] < a else -1))
print(*ans)
