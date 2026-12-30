N = int(input())
zero = one = 0
ans = 0
for c in input():
    if c == "0":
        zero, one = 1, zero + one
    else:
        zero, one = one, zero + 1
    ans += one
print(ans)
