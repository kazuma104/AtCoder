S = input()
h = len(S) // 2 - 1
while S[:h] != S[h:2 * h]:
    h -= 1
print(2 * h)
