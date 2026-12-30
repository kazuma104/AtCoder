N = int(input())
S = input().split()
go = {}  # 今の頂点 * 128 + 文字 -> 次の頂点
count = [0]  # 通った回数
ans = 0
for s in S:
    v = 0
    for c in s.encode():
        key = v * 128 + c
        u = go.get(key)
        if u is None:
            u = len(count)
            go[key] = u
            count.append(0)
        ans += count[u]
        count[u] += 1
        v = u
print(ans)
