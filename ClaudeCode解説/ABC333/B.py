def side(s):
    return abs(ord(s[0]) - ord(s[1])) in (1, 4)

print("Yes" if side(input()) == side(input()) else "No")
