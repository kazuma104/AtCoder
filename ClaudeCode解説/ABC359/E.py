N = int(input())
H = [0] + list(map(int, input().split()))
need = [0] * (N + 1)
stack = [0]  # 0 は、一番左の壁
for i in range(1, N + 1):
    while len(stack) > 1 and H[stack[-1]] <= H[i]:
        stack.pop()
    j = stack[-1]
    need[i] = need[j] + (i - j) * H[i]
    stack.append(i)
print(*[x + 1 for x in need[1:]])
