N, M = map(int, input().split())
A = list(map(int, input().split()))
X = [list(map(int, input().split())) for _ in range(N)]
total = [sum(col) for col in zip(*X)]
print("Yes" if all(t >= a for t, a in zip(total, A)) else "No")
