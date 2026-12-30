import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
S = input().strip()

count = [0] * (N + 1)
for i in range(1, N + 1):
    found = i >= 2 and S[i - 2:i] == "AC"  # i 文字目の C で終わる
    count[i] = count[i - 1] + found

for _ in range(Q):
    l, r = map(int, input().split())
    print(count[r] - count[l])
