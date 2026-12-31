N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
for _ in range(int(input())):
    t, d = map(int, input().split())
    q, r = P[t - 1]
    print(d + (r - d) % q)
