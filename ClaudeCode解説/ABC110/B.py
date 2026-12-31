N, M, X, Y = map(int, input().split())
x = list(map(int, input().split()))
y = list(map(int, input().split()))
print("No War" if max(x + [X]) < min(y + [Y]) else "War")
