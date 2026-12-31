N = int(input())


def ask(a, b, c, d):
    print("?", a, b, c, d, flush=True)
    return int(input())


def search(count):  # count(m) = 1 〜 m 番目にあるルークの数
    low, high = 1, N  # 空の行（列）は low 〜 high の中
    while low < high:
        m = (low + high) // 2
        if count(m) == m:
            low = m + 1
        else:
            high = m
    return low


row = search(lambda m: ask(1, m, 1, N))
col = search(lambda m: ask(1, N, 1, m))
print("!", row, col, flush=True)
