N = int(input())
S = input()
print("Yes" if S[:N // 2] * 2 == S else "No")
