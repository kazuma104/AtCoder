N = int(input())
A = list(map(int, input().split()))
change = [0] * (N + 1)
givers = 0  # この年に石を渡す人の数
B = []
for i, a in enumerate(A):
    givers += change[i]
    s = a + givers
    years = N - 1 - i  # 残りの年数
    if s > years:
        B.append(s - years)
    else:
        B.append(0)
        change[i + s + 1] -= 1
    change[i + 1] += 1
print(*B)
