N = int(input())
last = [0] * (N + 1)  # その値が最後に出た場所
ans = 0
for i, a in enumerate(map(int, input().split()), 1):
    ans += (i - last[a]) * (N - i + 1)
    last[a] = i
print(ans)
