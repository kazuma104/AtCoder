from math import comb, gcd

N, M, Y = map(int, input().split())
A = list(map(int, input().split()))
# layers[k] = 大きさ k の集合の、最小公倍数の一覧（Y をこえたものは捨てる）
layers = [[1]] + [[] for _ in range(N)]
for a in A:
    for k in range(N - 1, -1, -1):
        new = layers[k + 1]
        for x in layers[k]:
            y = x // gcd(x, a) * a
            if y <= Y:
                new.append(y)
ans = 0
for k in range(M, N + 1):
    ans += (-1) ** (k - M) * comb(k, M) * sum([Y // x for x in layers[k]])
print(ans)
