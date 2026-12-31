N = int(input())
stack = []
for a in map(int, input().split()):
    if stack and stack[-1][0] == a:
        stack[-1][1] += 1
        if stack[-1][1] == 4:
            stack.pop()
    else:
        stack.append([a, 1])
print(sum(c for a, c in stack))
