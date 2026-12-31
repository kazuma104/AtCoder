N = int(input())
M = []
for _ in range(N):
    S, T = input().split()
    M.append((int(T), S))
M.sort()
print(M[-2][1])
