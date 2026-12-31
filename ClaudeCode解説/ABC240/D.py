N = int(input())
A = list(map(int, input().split()))
stack = []  # (数, 続いた個数)
answer = []
for a in A:
    if stack and stack[-1][0] == a:
        stack.append((a, stack[-1][1] + 1))
    else:
        stack.append((a, 1))
    if stack[-1][1] == a:
        del stack[-a:]
    answer.append(len(stack))
print("\n".join(map(str, answer)))
