stack = []
for c in input():
    stack.append(c)
    if stack[-3:] == ["A", "B", "C"]:
        del stack[-3:]
print("".join(stack))
