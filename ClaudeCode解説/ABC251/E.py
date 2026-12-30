N = int(input())
A = list(map(int, input().split()))
INF = 10**18


def solve(do, skip):
    # do, skip は「行動 N をした・しなかった」から始める
    for a in A[:-1]:
        do, skip = min(do, skip) + a, do
    return do, skip


# 行動 N をする場合（費用は最初に払っておく）
do, skip = solve(A[-1], INF)
ans = min(do, skip)
# 行動 N をしない場合：行動 N-1 は必ずする
do, skip = solve(INF, 0)
ans = min(ans, do)
print(ans)
