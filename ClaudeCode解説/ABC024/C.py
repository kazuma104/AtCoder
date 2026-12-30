import sys
input = sys.stdin.readline

N, D, K = map(int, input().split())
days = [tuple(map(int, input().split())) for _ in range(D)]
for _ in range(K):
    S, T = map(int, input().split())
    left = right = S  # 今いることができる範囲
    for day, (L, R) in enumerate(days, 1):
        if L <= right and left <= R:  # 範囲が重なる
            left = min(left, L)
            right = max(right, R)
        if left <= T <= right:
            print(day)
            break
