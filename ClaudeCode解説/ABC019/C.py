N = int(input())
A = list(map(int, input().split()))

groups = set()
for a in A:
    while a % 2 == 0:
        a //= 2
    groups.add(a)
print(len(groups))
