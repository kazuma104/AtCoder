N, K = map(int, input().split())
A = set(map(int, input().split()))
m = 0
while m < K and m in A:
    m += 1
print(m)
