N, K = map(int, input().split())
A = [0] + list(map(int, input().split()))

route = []
order = [-1] * (N + 1)  # 何番目に来たか
now = 1
while order[now] == -1:
    order[now] = len(route)
    route.append(now)
    now = A[now]

start = order[now]  # 輪の始まり
length = len(route) - start
if K < start:
    print(route[K])
else:
    print(route[start + (K - start) % length])
