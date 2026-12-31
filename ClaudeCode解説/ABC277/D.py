N, M = map(int, input().split())
A = sorted(map(int, input().split()))
groups = [A[0]]  # かたまりごとの合計
for i in range(1, N):
    if A[i] - A[i - 1] <= 1:
        groups[-1] += A[i]
    else:
        groups.append(A[i])
if len(groups) > 1 and A[0] == 0 and A[-1] == M - 1:
    groups[0] += groups.pop()
print(sum(A) - max(groups))
