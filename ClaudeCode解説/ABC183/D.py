import sys
input = sys.stdin.readline

N, W = map(int, input().split())
diff = [0] * (2 * 10**5 + 1)
for _ in range(N):
    s, t, p = map(int, input().split())
    diff[s] += p
    diff[t] -= p

now = 0
answer = "Yes"
for d in diff:
    now += d
    if now > W:
        answer = "No"
print(answer)
