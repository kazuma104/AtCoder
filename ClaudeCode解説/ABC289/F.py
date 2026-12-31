def solve():
    sx, sy = map(int, input().split())
    tx, ty = map(int, input().split())
    a, b, c, d = map(int, input().split())
    if (sx - tx) % 2 or (sy - ty) % 2:
        return None
    for first in (0, 1):
        x, y = sx, sy
        moves = []
        if first:
            moves.append((a, c))
            x, y = 2 * a - x, 2 * c - y
        if (x != tx and a == b) or (y != ty and c == d):
            continue
        while x != tx or y != ty:
            p = [a, a]
            q = [c, c]
            if x < tx:  # +2
                p = [a, a + 1]
                x += 2
            elif x > tx:  # -2
                p = [a + 1, a]
                x -= 2
            if y < ty:
                q = [c, c + 1]
                y += 2
            elif y > ty:
                q = [c + 1, c]
                y -= 2
            moves.append((p[0], q[0]))
            moves.append((p[1], q[1]))
        return moves
    return None


moves = solve()
if moves is None:
    print("No")
else:
    print("Yes")
    for x, y in moves:
        print(x, y)
