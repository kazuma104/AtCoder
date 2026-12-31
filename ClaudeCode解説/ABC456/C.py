S = input()
ans = 0
length = 0
before = ""
for c in S:
    length = 1 if c == before else length + 1
    ans += length
    before = c
print(ans % 998244353)
