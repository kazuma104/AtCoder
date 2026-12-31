from itertools import permutations

S, K = input().split()
words = sorted(set(permutations(S)))
print("".join(words[int(K) - 1]))
