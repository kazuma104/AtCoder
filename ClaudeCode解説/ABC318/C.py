N, D, P = map(int, input().split())
F = sorted(map(int, input().split()), reverse=True)
print(sum(min(P, sum(F[i:i + D])) for i in range(0, N, D)))
