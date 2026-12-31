N = int(input())
S = input()
ans = [i + 1 for i in range(N) if S[i] == "x"]
ans += [N] * (N - len(ans))
print("\n".join(map(str, ans)))
