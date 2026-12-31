N = int(input())
X = [int(x) - 1 for x in input().split()]
C = list(map(int, input().split()))
state = [0] * N  # 0 はまだ、1 以上は「何回目にたどったか」
ans = 0
for s in range(N):
    v = s
    while state[v] == 0:
        state[v] = s + 1
        v = X[v]
    if state[v] == s + 1:  # 今回たどった所にもどった → 輪を見つけた
        smallest = C[v]
        u = X[v]
        while u != v:
            smallest = min(smallest, C[u])
            u = X[u]
        ans += smallest
print(ans)
