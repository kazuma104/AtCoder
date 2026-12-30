import sys
input = sys.stdin.readline

N = int(input())
skills = [list(map(int, input().split())) for _ in range(N)]
need = [False] * (N + 1)
need[N] = True
total = 0
for i in range(N, 0, -1):
    if need[i]:
        T, K, *A = skills[i - 1]
        total += T
        for a in A:
            need[a] = True
print(total)
