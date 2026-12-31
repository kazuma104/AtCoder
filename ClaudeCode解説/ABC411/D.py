import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
parent = [0]
text = [""]
have = [0] * (N + 1)  # 0 番はサーバー
for _ in range(Q):
    q = input().split()
    p = int(q[1])
    if q[0] == "1":
        have[p] = have[0]
    elif q[0] == "2":
        parent.append(have[p])
        text.append(q[2])
        have[p] = len(text) - 1
    else:
        have[0] = have[p]
parts = []
v = have[0]
while v:
    parts.append(text[v])
    v = parent[v]
print("".join(reversed(parts)))
