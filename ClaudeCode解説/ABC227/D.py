N, K = map(int, input().split())
A = list(map(int, input().split()))
ok, ng = 0, sum(A) // K + 1
while ng - ok > 1:
    P = (ok + ng) // 2
    if sum(min(a, P) for a in A) >= K * P:
        ok = P
    else:
        ng = P
print(ok)
