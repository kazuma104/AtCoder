N = int(input())
A = list(map(int, input().split()))
print(max(range(2, 1001), key=lambda k: sum(a % k == 0 for a in A)))
