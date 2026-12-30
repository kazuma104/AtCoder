N = int(input())
a = list(map(int, input().split()))
X = 0
for v in a:
    X ^= v
print(*[v ^ X for v in a])
