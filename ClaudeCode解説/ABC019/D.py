def ask(a, b):
    print("?", a, b, flush=True)  # flush で、すぐに送る
    return int(input())


N = int(input())

# 頂点1から一番遠い頂点 u を探す
far = 0
u = 1
for v in range(2, N + 1):
    d = ask(1, v)
    if d > far:
        far = d
        u = v

# u から一番遠い距離が直径(1 との距離はもう分かっている)
diameter = far
for v in range(2, N + 1):
    if v != u:
        diameter = max(diameter, ask(u, v))

print("!", diameter, flush=True)
