from itertools import groupby

N, K = map(int, input().split())
S = input()
blocks = ["".join(g) for _, g in groupby(S)]
count = 0
for i, b in enumerate(blocks):
    if b[0] == "1":
        count += 1
        if count == K:
            blocks[i - 1], blocks[i] = blocks[i], blocks[i - 1]
            break
print("".join(blocks))
