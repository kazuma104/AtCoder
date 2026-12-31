def is_pal(s):
    return s == s[::-1]

S = input()
h = len(S) // 2
print("Yes" if is_pal(S) and is_pal(S[:h]) and is_pal(S[h + 1:]) else "No")
