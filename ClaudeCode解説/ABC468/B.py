M, D = map(int, input().split())
S = input()
print(sum("G" not in S[max(0, x - D):x + D + 1] for x in range(M)))
