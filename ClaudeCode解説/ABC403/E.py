import sys


def main():
    data = sys.stdin.read().split()
    go = {}  # 頂点 * 128 + 文字 -> 次の頂点
    alive = [0]
    dead = [False]
    ans = 0
    out = []
    for i in range(1, len(data), 2):
        path = [0]
        v = 0
        ok = True
        for c in data[i + 1].encode():
            key = v * 128 + c
            v = go.get(key)
            if v is None:
                v = len(alive)
                go[key] = v
                alive.append(0)
                dead.append(False)
            if dead[v]:
                ok = False
                break
            path.append(v)
        if ok:
            if data[i] == "1":
                dead[v] = True
                change = -alive[v]
            else:
                change = 1
            for v in path:
                alive[v] += change
            ans += change
        out.append(ans)
    print("\n".join(map(str, out)))


main()
