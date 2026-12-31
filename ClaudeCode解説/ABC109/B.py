N = int(input())
W = [input() for _ in range(N)]
unique = len(set(W)) == N
chain = all(W[i][-1] == W[i + 1][0] for i in range(N - 1))
print("Yes" if unique and chain else "No")
