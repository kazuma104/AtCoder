N = int(input())
v = sorted(map(int, input().split()))
now = v[0]
for x in v[1:]:
    now = (now + x) / 2
print(now)
