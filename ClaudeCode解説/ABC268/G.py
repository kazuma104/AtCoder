import sys


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    names = data[1:]
    MOD = 998244353
    half = (MOD + 1) // 2
    child = [{}]  # トライ木の子
    end = [0]  # ここで終わる名前の数
    through = [0]  # ここを通る名前の数
    last = []
    for s in names:
        v = 0
        for c in s:
            if c not in child[v]:
                child[v][c] = len(child)
                child.append({})
                end.append(0)
                through.append(0)
            v = child[v][c]
            through[v] += 1
        end[v] = 1
        last.append(v)
    # 根からの道の上の、名前の終わりの数
    above = [0] * len(child)
    for v in range(len(child)):  # 親の番号は子より小さい
        for to in child[v].values():
            above[to] = above[v] + end[v]
    for v in last:
        a = above[v]
        b = through[v] - 1
        print((1 + a + (N - 1 - a - b) * half) % MOD)


main()
