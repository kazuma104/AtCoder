N = int(input())
A = list(map(int, input().split()))
want = 1  # 次に欲しい数
for a in A:
    if a == want:
        want += 1
kept = want - 1
print(N - kept if kept > 0 else -1)
