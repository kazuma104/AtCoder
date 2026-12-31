from itertools import groupby

for _ in range(int(input())):
    N = int(input())
    S = input()
    longest = {"0": 0, "1": 0}
    for c, group in groupby(S):
        longest[c] = max(longest[c], len(list(group)))
    zero = S.count("0")
    one = N - zero
    print(min(one + 2 * (zero - longest["0"]), zero + 2 * (one - longest["1"])))
