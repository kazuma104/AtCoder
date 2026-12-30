N = int(input())
S = input()
stack = []
opened = 0
for c in S:
    if c == ")" and opened > 0:
        while stack.pop() != "(":
            pass
        opened -= 1
    else:
        if c == "(":
            opened += 1
        stack.append(c)
print("".join(stack))
