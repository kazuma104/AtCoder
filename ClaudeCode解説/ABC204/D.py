N = int(input())
T = list(map(int, input().split()))
total = sum(T)
bits = 1  # x ビット目が 1 なら、合計 x を作れる
for t in T:
    bits |= bits << t
x = (total + 1) // 2  # 半分以上で、作れる最小の合計
while not bits >> x & 1:
    x += 1
print(x)
