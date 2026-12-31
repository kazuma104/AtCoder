import sys
input = sys.stdin.readline

N, A, B = map(int, input().split())
h = [int(input()) for _ in range(N)]
extra = A - B  # 中心にしたとき、余分に与えるダメージ


def possible(T):
    need = 0
    for x in h:
        rest = x - B * T
        if rest > 0:
            need += (rest + extra - 1) // extra  # 切り上げ
    return need <= T


ng, ok = 0, 10**9
while ok - ng > 1:
    mid = (ok + ng) // 2
    if possible(mid):
        ok = mid
    else:
        ng = mid
print(ok)
