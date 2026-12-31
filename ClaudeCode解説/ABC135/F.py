s = input()
t = input()
n, m = len(s), len(t)

# fail[i] = t の先頭 i 文字で、先頭と末尾が一致する最大の長さ
fail = [0] * (m + 1)
j = 0
for i in range(1, m):
    while j > 0 and t[i] != t[j]:
        j = fail[j]
    if t[i] == t[j]:
        j += 1
    fail[i + 1] = j

# match[p] = s の繰り返しの位置 p から、t が始まるか
match = [False] * n
j = 0
text = s * ((n + m) // n + 1)
for i in range(n + m - 1):
    c = text[i]
    while j > 0 and (j == m or c != t[j]):
        j = fail[j]
    if j < m and c == t[j]:
        j += 1
    if j == m:
        match[(i - m + 1) % n] = True


def solve():
    best = 0
    seen = [False] * n
    for start in range(n):
        if match[start] or seen[start]:
            continue
        # 一致しない位置から出発して、輪を1周する
        length = 0
        p = start
        while not seen[p]:
            seen[p] = True
            length = length + 1 if match[p] else 0
            best = max(best, length)
            p = (p + m) % n
    # 調べていない位置があれば、輪の全部で一致している
    return best if all(seen) else -1


print(solve())
