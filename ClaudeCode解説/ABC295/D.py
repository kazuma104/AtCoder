S = input()
count = [0] * 1024
count[0] = 1  # 何も見ていないとき
now = 0
ans = 0
for c in S:
    now ^= 1 << int(c)
    ans += count[now]
    count[now] += 1
print(ans)
