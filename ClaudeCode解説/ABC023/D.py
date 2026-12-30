import sys
input = sys.stdin.readline

N = int(input())
balloons = [tuple(map(int, input().split())) for _ in range(N)]


def possible(X):
    # 全部を高さ X 以下で割れるか
    limits = sorted((X - h) // s for h, s in balloons)
    return all(limit >= i for i, limit in enumerate(limits))


ng = max(h for h, s in balloons) - 1
ok = max(h + s * (N - 1) for h, s in balloons)
while ok - ng > 1:
    mid = (ok + ng) // 2
    if possible(mid):
        ok = mid
    else:
        ng = mid
print(ok)
