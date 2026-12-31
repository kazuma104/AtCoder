N, K = map(int, input().split())
R, S, P = map(int, input().split())
T = list(input())
score = {"r": P, "s": R, "p": S}  # 相手の手 → 勝ったときの点

total = 0
for i in range(N):
    if i >= K and T[i] == T[i - K]:
        T[i] = "x"  # 今回は勝てない
    else:
        total += score[T[i]]
print(total)
