N = int(input())
S = list(map(int, input().split()))
T = list(map(int, input().split()))
for i in range(2 * N):
    now = i % N
    to = (i + 1) % N
    T[to] = min(T[to], T[now] + S[now])
print("\n".join(map(str, T)))
