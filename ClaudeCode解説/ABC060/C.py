N, T = map(int, input().split())
t = list(map(int, input().split()))

total = T  # 最後の人の分
for now, following in zip(t, t[1:]):
    total += min(T, following - now)
print(total)
