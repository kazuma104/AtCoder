N, X = map(int, input().split())
print("Yes" if sum(map(int, input().split())) - N // 2 <= X else "No")
