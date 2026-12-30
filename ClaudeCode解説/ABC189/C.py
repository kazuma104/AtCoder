N = int(input())
A = list(map(int, input().split())) + [0]  # 最後に全部取り出すための 0
stack = []  # (左端, 高さ)
best = 0
for i, a in enumerate(A):
    left = i
    while stack and stack[-1][1] >= a:
        left, height = stack.pop()
        best = max(best, height * (i - left))
    stack.append((left, a))
print(best)
