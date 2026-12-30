T = int(input())
N = int(input())
A = list(map(int, input().split()))
M = int(input())
B = list(map(int, input().split()))

i = 0  # まだ売っていない、一番古いたこ焼き
ok = True
for b in B:
    while i < N and A[i] + T < b:  # 古すぎるので捨てる
        i += 1
    if i == N or A[i] > b:  # 残っていない、またはまだ焼けていない
        ok = False
        break
    i += 1  # 売る

print("yes" if ok else "no")
