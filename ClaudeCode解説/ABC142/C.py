N = int(input())
A = list(map(int, input().split()))
order = [0] * N
for i, a in enumerate(A, start=1):
    order[a - 1] = i
print(*order)
