N, M, X = map(int, input().split())
A = list(map(int, input().split()))
left = sum(a < X for a in A)
print(min(left, M - left))
