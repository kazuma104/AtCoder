N = int(input())
L = list(map(int, input().split()))
print(min(abs(sum(L[:i]) - sum(L[i:])) for i in range(1, N)))
