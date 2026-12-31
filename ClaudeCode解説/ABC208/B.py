from math import factorial

P = int(input())
ans = 0
for i in range(10, 0, -1):
    f = factorial(i)
    ans += P // f
    P %= f
print(ans)
