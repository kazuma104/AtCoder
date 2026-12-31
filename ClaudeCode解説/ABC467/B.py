ans = 0
for _ in range(int(input())):
    A, B, S = input().split()
    if S == "keep":
        ans += int(B) - int(A)
print(ans)
