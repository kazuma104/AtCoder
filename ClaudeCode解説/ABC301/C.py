from collections import Counter

S = Counter(input())
T = Counter(input())
need_s = need_t = 0
ok = True
for c in "abcdefghijklmnopqrstuvwxyz":
    if S[c] != T[c] and c not in "atcoder":
        ok = False
    need_s += max(0, T[c] - S[c])
    need_t += max(0, S[c] - T[c])
print("Yes" if ok and need_s <= S["@"] and need_t <= T["@"] else "No")
