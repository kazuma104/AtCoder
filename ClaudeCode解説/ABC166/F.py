import sys
input = sys.stdin.readline

N, a, b, c = map(int, input().split())
value = {"A": a, "B": b, "C": c}
S = [input().strip() for _ in range(N)]

answer = []
for i in range(N):
    x, y = S[i]
    if value[x] == value[y] == 0:
        answer = None
        break
    if value[x] > value[y]:
        x, y = y, x  # x を小さい方にする
    elif value[x] == value[y] and i + 1 < N and y in S[i + 1]:
        x, y = y, x  # 次にも使う方を増やす
    value[x] += 1
    value[y] -= 1
    answer.append(x)

if answer is None:
    print("No")
else:
    print("Yes")
    print("\n".join(answer))
