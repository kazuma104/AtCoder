N = int(input())
X = list(map(int, input().split()))
print(min(sum((x - P)**2 for x in X) for P in range(1, 101)))
