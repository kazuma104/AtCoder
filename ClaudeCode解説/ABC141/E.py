N = int(input())
S = input()


def possible(L):
    first = {}  # 部分文字列 → 初めて現れた位置
    for i in range(N - L + 1):
        part = S[i:i + L]
        if part in first:
            if i - first[part] >= L:
                return True
        else:
            first[part] = i
    return False


ok, ng = 0, N
while ng - ok > 1:
    middle = (ok + ng) // 2
    if possible(middle):
        ok = middle
    else:
        ng = middle
print(ok)
