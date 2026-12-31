N = int(input())
names = []
total = 0
for _ in range(N):
    s, c = input().split()
    names.append(s)
    total += int(c)
print(sorted(names)[total % N])
