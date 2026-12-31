import sys


def main():
    S = sys.stdin.read().split()[1:]
    go = {}  # 頂点 * 128 + 文字 -> 次の頂点
    near = [0]
    out = []
    for s in S:
        rest = len(s)  # 今の頂点より後ろの文字数
        best = rest
        v = 0
        for c in s.encode():
            rest -= 1
            key = v * 128 + c
            v = go.get(key)
            if v is None:
                v = len(near)
                go[key] = v
                near.append(rest)
            else:
                if rest + near[v] < best:
                    best = rest + near[v]
                if rest < near[v]:
                    near[v] = rest
        out.append(best)
    print("\n".join(map(str, out)))


main()
