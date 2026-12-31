N = int(input())
A = list(map(int, input().split()))
print(max(x for x in range(N + 1) if sum(a >= x for a in A) >= x))
