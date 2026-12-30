N = int(input())
S = sorted(map(int, input().split()), reverse=True)

alive = [S[0]]
rest = S[1:]
ok = True
for _ in range(N):
    children = []
    next_rest = []
    i = 0  # 次に産むスライム
    for x in rest:
        if i < len(alive) and x < alive[i]:
            children.append(x)
            i += 1
        else:
            next_rest.append(x)
    if i < len(alive):  # 産めないスライムがいた
        ok = False
        break
    alive = sorted(alive + children, reverse=True)
    rest = next_rest
print("Yes" if ok else "No")
