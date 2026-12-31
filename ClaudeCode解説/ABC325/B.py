N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
print(max(sum(w for w, x in P if 9 <= (t + x) % 24 <= 17) for t in range(24)))
