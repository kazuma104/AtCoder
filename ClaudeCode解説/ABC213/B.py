N = int(input())
A = list(map(int, input().split()))
order = sorted((a, i + 1) for i, a in enumerate(A))
print(order[-2][1])
