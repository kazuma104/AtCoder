N = int(input())
S = "x" + input() + "x"
print(sum(S[i:i + 3] == "xxx" for i in range(N)))
