N = int(input())
ans = 0
j = 1
for i in range(1, N + 1):
    j = max(j, i)
    while j < N:
        print("?", i, j + 1, flush=True)
        if input() == "No":
            break
        j += 1
    ans += j - i
print("!", ans, flush=True)
