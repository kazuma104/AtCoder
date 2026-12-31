import sys
input = sys.stdin.readline

N = int(input())
S = list(input().strip())
time = [-1] * N  # 最後に書き変えた時刻
last, kind = -1, ""
for q in range(int(input())):
    t, x, c = input().split()
    if t == "1":
        S[int(x) - 1] = c
        time[int(x) - 1] = q
    else:
        last, kind = q, t
for i in range(N):
    if time[i] < last:
        S[i] = S[i].lower() if kind == "2" else S[i].upper()
print("".join(S))
