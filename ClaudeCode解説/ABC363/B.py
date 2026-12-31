N, T, P = map(int, input().split())
L = sorted(map(int, input().split()), reverse=True)
print(max(0, T - L[P - 1]))
