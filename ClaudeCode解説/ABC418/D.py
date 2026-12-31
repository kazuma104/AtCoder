N = int(input())
T = input()
count = [1, 0]  # 0 の個数が偶数・奇数だった場所の数
p = 0
ans = 0
for c in T:
    if c == "0":
        p ^= 1
    ans += count[p]
    count[p] += 1
print(ans)
