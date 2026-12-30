K, N = map(int, input().split())
pairs = [input().split() for _ in range(N)]
word = [None] * (K + 1)  # word[d] = 数字 d に対応する文字列


def search(i, p, q):
    # i 番目の組の、p 個目の数字・文字列の q 文字目から先を調べる
    if i == N:
        return True
    v, w = pairs[i]
    if p == len(v):
        return q == len(w) and search(i + 1, 0, 0)
    d = int(v[p])
    if word[d] is not None:
        return w.startswith(word[d], q) and search(i, p + 1, q + len(word[d]))
    for length in range(1, 4):
        if q + length > len(w):
            break
        word[d] = w[q:q + length]
        if search(i, p + 1, q + length):
            return True
        word[d] = None  # 失敗したので元に戻す
    return False


search(0, 0, 0)
for d in range(1, K + 1):
    print(word[d])
