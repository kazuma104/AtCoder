N = int(input())
A = list(map(int, input().split()))
TOP = 200000
g = list(range(TOP + 1))
for d in range(2, 448):
    s = d * d
    for m in range(s, TOP + 1, s):
        while g[m] % s == 0:
            g[m] //= s
count = {}
for a in A:
    if a > 0:
        count[g[a]] = count.get(g[a], 0) + 1
zero = A.count(0)
ans = zero * (zero - 1) // 2 + zero * (N - zero)
ans += sum(c * (c - 1) // 2 for c in count.values())
print(ans)
