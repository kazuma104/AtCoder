A, B, K = map(int, input().split())
divs = [d for d in range(min(A, B), 0, -1) if A % d == 0 and B % d == 0]
print(divs[K - 1])
