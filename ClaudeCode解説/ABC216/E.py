N, K = map(int, input().split())
A = list(map(int, input().split()))


def rides(x):
    # 楽しさが x より大きい間、全部乗る回数
    return sum(a - x for a in A if a > x)


ng, ok = -1, max(A)
while ok - ng > 1:
    x = (ok + ng) // 2
    if rides(x) <= K:
        ok = x
    else:
        ng = x
x = ok
total = sum((a + x + 1) * (a - x) // 2 for a in A if a > x)
print(total + (K - rides(x)) * x)
