X = int(input())
ans = 1
for b in range(2, 32):
    p = b * b
    while p <= X:
        ans = max(ans, p)
        p *= b
print(ans)
