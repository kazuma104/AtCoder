from itertools import accumulate

N = int(input())
S = input()
P = [0] + list(accumulate(map(int, S)))
c = P[-1]
print(c - max(P[i + c] - P[i] for i in range(N - c + 1)))
