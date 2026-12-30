from itertools import accumulate, groupby

N, K = map(int, input().split())
S = input()

runs = [len(list(group)) for key, group in groupby(S)]
if S[0] == "0":
    runs = [0] + runs  # 先頭を 1 のかたまりにする
if S[-1] == "0":
    runs = runs + [0]  # 末尾を 1 のかたまりにする

total = [0] + list(accumulate(runs))
best = 0
for i in range(0, len(runs), 2):  # 1 のかたまりから始める
    j = min(i + 2 * K + 1, len(runs))
    best = max(best, total[j] - total[i])
print(best)
