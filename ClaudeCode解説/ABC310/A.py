N, P, Q = map(int, input().split())
print(min(P, Q + min(map(int, input().split()))))
