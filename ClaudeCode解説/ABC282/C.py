N = int(input())
S = input()
inside = False
ans = []
for c in S:
    if c == '"':
        inside = not inside
    elif c == "," and not inside:
        c = "."
    ans.append(c)
print("".join(ans))
