N = int(input())
a = list(map(int, input().split()))

colors = {x // 400 for x in a if x < 3200}
free = sum(1 for x in a if x >= 3200)
print(max(1, len(colors)), len(colors) + free)
