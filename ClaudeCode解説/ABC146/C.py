A, B, X = map(int, input().split())
ok, ng = 0, 10**9 + 1
while ng - ok > 1:
    middle = (ok + ng) // 2
    if A * middle + B * len(str(middle)) <= X:
        ok = middle
    else:
        ng = middle
print(ok)
