from math import gcd

K = int(input())
# total[g] = c を 1〜K で動かしたときの gcd(g, c) の合計
total = [0] + [sum(gcd(g, c) for c in range(1, K + 1)) for g in range(1, K + 1)]
print(sum(total[gcd(a, b)] for a in range(1, K + 1) for b in range(1, K + 1)))
