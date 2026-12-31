N = int(input())
A = list(map(int, input().split()))
highest = 0
total = 0
for a in A:
    highest = max(highest, a)
    total += highest - a
print(total)
