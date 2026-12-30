from itertools import accumulate

N = int(input())
A = list(map(int, input().split()))
left = [-1] * N  # 左で、A[i] 以上の一番近い場所
right = [N] * N  # 右で、A[i] より大きい一番近い場所
stack = []
for i in range(N):
    while stack and A[stack[-1]] < A[i]:
        right[stack.pop()] = i
    if stack:
        left[i] = stack[-1]
    stack.append(i)
change = [0] * (N + 3)
for i in range(N):
    a, b = i - left[i], right[i] - i
    change[1] += A[i]
    change[min(a, b) + 1] -= A[i]
    change[max(a, b) + 1] -= A[i]
    change[a + b + 1] += A[i]
ans = list(accumulate(accumulate(change)))
print("\n".join(map(str, ans[1:N + 1])))
