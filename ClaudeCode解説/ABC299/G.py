N, M = map(int, input().split())
A = list(map(int, input().split()))
last = {a: i for i, a in enumerate(A)}  # 最後に出てくる場所
stack = []
inside = [False] * (M + 1)
for i, a in enumerate(A):
    if inside[a]:
        continue
    while stack and stack[-1] > a and last[stack[-1]] > i:
        inside[stack.pop()] = False
    stack.append(a)
    inside[a] = True
print(*stack)
