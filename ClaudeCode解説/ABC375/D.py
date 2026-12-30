S = input()
count = {}
total = {}
ans = 0
for k, c in enumerate(S):
    n, s = count.get(c, 0), total.get(c, 0)
    ans += n * (k - 1) - s
    count[c] = n + 1
    total[c] = s + k
print(ans)
