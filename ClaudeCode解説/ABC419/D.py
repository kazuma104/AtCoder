import sys
input = sys.stdin.readline

N, M = map(int, input().split())
S = input().strip()
T = input().strip()
change = [0] * (N + 2)
for _ in range(M):
    l, r = map(int, input().split())
    change[l - 1] += 1
    change[r] -= 1
ans = []
k = 0
for i in range(N):
    k += change[i]
    ans.append(T[i] if k % 2 else S[i])
print("".join(ans))
