N = int(input())
ans = ""
for i in range(N + 1):
    c = "-"
    for j in range(1, 10):
        if N % j == 0 and i % (N // j) == 0:
            c = str(j)
            break
    ans += c
print(ans)
