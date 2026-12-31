N, T, A = map(int, input().split())
print("Yes" if max(T, A) * 2 > N else "No")
