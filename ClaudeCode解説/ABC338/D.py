from itertools import accumulate

N, M = map(int, input().split())
X = [int(x) - 1 for x in input().split()]
diff = [0] * (N + 1)
for a, b in zip(X, X[1:]):
    if a > b:
        a, b = b, a
    d = b - a
    # どの橋でも d。a 〜 b-1 の橋なら N - d
    diff[0] += d
    diff[a] += N - 2 * d
    diff[b] -= N - 2 * d
print(min(list(accumulate(diff))[:N]))
