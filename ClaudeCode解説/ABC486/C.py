N, K = map(int, input().split())
S = input()
print(sum(S[i] == "o" and (i < K or S[i - K] != "o") for i in range(N)))
