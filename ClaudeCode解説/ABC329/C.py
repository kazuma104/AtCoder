N = int(input())
S = input()
longest = {}
run = 0
for i, c in enumerate(S):
    if i > 0 and S[i - 1] == c:
        run += 1
    else:
        run = 1
    longest[c] = max(longest.get(c, 0), run)
print(sum(longest.values()))
