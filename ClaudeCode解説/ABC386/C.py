K = int(input())
S = input()
T = input()
i = 0
while i < len(S) and i < len(T) and S[i] == T[i]:
    i += 1
if S == T or S[i + 1:] == T[i + 1:] or S[i + 1:] == T[i:] or S[i:] == T[i + 1:]:
    print("Yes")
else:
    print("No")
