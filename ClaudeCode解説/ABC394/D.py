S = input()
pair = {")": "(", "]": "[", ">": "<"}
stack = []
ok = True
for c in S:
    if c in pair:
        if not stack or stack.pop() != pair[c]:
            ok = False
            break
    else:
        stack.append(c)
print("Yes" if ok and not stack else "No")
