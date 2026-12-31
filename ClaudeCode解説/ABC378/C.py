N = int(input())
last = {}
B = []
for i, a in enumerate(map(int, input().split()), 1):
    B.append(last.get(a, -1))
    last[a] = i
print(*B)
