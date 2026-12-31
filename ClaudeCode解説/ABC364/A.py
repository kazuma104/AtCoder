N = int(input())
S = [input() for _ in range(N)]
bad = any(S[i] == S[i + 1] == "sweet" for i in range(N - 2))
print("No" if bad else "Yes")
