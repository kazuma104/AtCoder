def inversions(A):
    # 値を順位に直してから、BIT で「前にある、自分より大きい数」を数える
    rank = {v: i + 1 for i, v in enumerate(sorted(set(A)))}
    n = len(rank)
    bit = [0] * (n + 1)
    total = 0
    for k, a in enumerate(A):
        i = r = rank[a]
        total += k
        while i > 0:  # 自分以下の個数を引く
            total -= bit[i]
            i &= i - 1
        while r <= n:
            bit[r] += 1
            r += r & -r
    return total


N = int(input())
C = list(map(int, input().split()))
X = list(map(int, input().split()))
order = sorted(range(N), key=lambda i: C[i])  # 色の順（同じ色は元の順）
print(inversions(X) - inversions([C[i] * (N + 1) + X[i] for i in order]))
