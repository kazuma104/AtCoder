N, a = map(int, input().split())
k = input().strip()  # 大きいので文字列のまま
b = [0] + list(map(int, input().split()))

order = []  # 訪れた順
index = [-1] * (N + 1)
v = a
while index[v] == -1:
    index[v] = len(order)
    order.append(v)
    v = b[v]
head = index[v]  # ループの入口
L = len(order) - head

if len(k) <= 6 and int(k) < len(order):
    print(order[int(k)])
else:
    remainder = 0
    for digit in k:
        remainder = (remainder * 10 + int(digit)) % L
    print(order[head + (remainder - head) % L])
