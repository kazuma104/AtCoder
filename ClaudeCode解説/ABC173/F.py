import sys
input = sys.stdin.readline

N = int(input())
ans = sum(i * (N - i + 1) for i in range(1, N + 1))
for _ in range(N - 1):
    u, v = sorted(map(int, input().split()))
    ans -= u * (N - v + 1)
print(ans)
