N = int(input())
stack = []
for a in map(int, input().split()):
    while stack and stack[-1] == a:
        stack.pop()
        a += 1
    stack.append(a)
print(len(stack))
