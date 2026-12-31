N, K, X = map(int, input().split())
A = list(map(int, input().split()))
use = min(K, sum(a // X for a in A))  # むだなく使う枚数
total = sum(A) - use * X
rest = K - use
if rest > 0:
    # 残りの値段が大きいものから、0 円にする
    remain = sorted([a % X for a in A], reverse=True)
    total -= sum(remain[:rest])
print(total)
