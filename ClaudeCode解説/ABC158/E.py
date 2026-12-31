N, P = map(int, input().split())
S = input()

ans = 0
if P == 2 or P == 5:
    for i, c in enumerate(S, start=1):
        if int(c) % P == 0:
            ans += i
else:
    count = [0] * P
    count[0] = 1  # 空の部分
    remainder = 0
    ten = 1  # 10 の累乗の余り
    for c in reversed(S):
        remainder = (remainder + int(c) * ten) % P
        ten = ten * 10 % P
        ans += count[remainder]
        count[remainder] += 1
print(ans)
