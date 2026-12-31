import numpy as np

S = input()
T = input()
n = len(T)
K = int(input())
INF = 10**12
strings = [S]
change = np.full((26, 26), INF, dtype=np.int64)  # 1 文字から 1 文字への費用
np.fill_diagonal(change, 0)
rules = [[] for _ in range(26)]  # 2 文字以上になる置きかえ
for _ in range(K):
    c, a = input().split()
    c = ord(c) - 97
    if len(a) == 1:
        change[c, ord(a) - 97] = 1
    else:
        rules[c].append(len(strings))
        strings.append(a)
for k in range(26):
    change = np.minimum(change, change[:, k, None] + change[k])

longest = max(map(len, strings))
# code[k][j] = A_k の j 文字目。文字がない所は 26（費用は無限）
code = np.full((len(strings), longest), 26)
for k, s in enumerate(strings):
    for j, ch in enumerate(s):
        code[k, j] = ord(ch) - 97

D = np.full((n + 1, n + 1, 27), INF, dtype=np.int64)
F = np.full((n + 1, n + 1, len(strings), longest), INF, dtype=np.int64)  # j は 0 から
for length in range(1, n + 1):
    for l in range(n - length + 1):
        r = l + length
        direct = np.full(26, INF, dtype=np.int64)
        if length == 1:
            direct[ord(T[l]) - 97] = 0
        else:
            left = F[l, l + 1:r, :, :-1]
            right = D[l + 1:r, r][:, code[:, 1:]]
            F[l, r, :, 1:] = np.minimum((left + right).min(axis=0), INF)
            for c in range(26):
                for k in rules[c]:
                    direct[c] = min(direct[c], F[l, r, k, len(strings[k]) - 1] + 1)
        D[l, r, :26] = np.minimum((change + direct).min(axis=1), INF)
        F[l, r, :, 0] = D[l, r][code[:, 0]]  # 1 文字目だけで区間全部
ans = int(F[0, n, 0, len(S) - 1])
print(ans if ans < INF else -1)
