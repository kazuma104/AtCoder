n = int(input())
a = list(map(int, input().split()))

M = max(a)
a.remove(M)
r = min(a, key=lambda x: abs(2 * x - M))
print(M, r)
