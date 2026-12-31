N = int(input())
M = (N - 1).bit_length()
print(M, flush=True)
for i in range(M):
    drink = [j + 1 for j in range(N) if j >> i & 1]
    print(len(drink), *drink, flush=True)
S = input()
print(sum(1 << i for i in range(M) if S[i] == "1") + 1, flush=True)
