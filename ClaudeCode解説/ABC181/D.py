from collections import Counter

S = input()
have = Counter(S)
length = min(3, len(S))
answer = "No"
for x in range(0, 10**length, 8):
    if len(str(x)) == length:
        need = Counter(str(x))
        if all(have[c] >= n for c, n in need.items()):
            answer = "Yes"
            break
print(answer)
