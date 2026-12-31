S = input()
up = sum(c.isupper() for c in S)
print(S.upper() if up * 2 > len(S) else S.lower())
