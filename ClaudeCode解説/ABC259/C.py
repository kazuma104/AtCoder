from itertools import groupby


def compress(s):
    return [(c, len(list(group))) for c, group in groupby(s)]


S = compress(input())
T = compress(input())
ok = len(S) == len(T)
for (c, a), (d, b) in zip(S, T):
    if c != d or not (a == b or 2 <= a < b):
        ok = False
print("Yes" if ok else "No")
