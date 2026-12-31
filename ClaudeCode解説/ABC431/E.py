import sys


def main():
    data = sys.stdin.read().split()
    p = 1
    out = []
    for _ in range(int(data[0])):
        H, W = int(data[p]), int(data[p + 1])
        w = W + 2
        # まわりを壁 "#" で囲む
        S = "#" * w + "".join("#" + row + "#" for row in data[p + 2:p + 2 + H]) + "#" * w
        p += 2 + H
        move = (1, w, -1, -w)
        goal = (H * w + W + 1) * 4  # 右下のマスの右に、右向きで出た状態
        done = [False] * (4 * len(S))
        now = [(w + 1) * 4]
        cost = 0
        while not done[goal]:
            after = []
            while now:
                s = now.pop()
                if done[s]:
                    continue
                done[s] = True
                v, d = s >> 2, s & 3
                c = S[v]
                if c == "#":
                    continue
                a = (v + move[d]) * 4 + d
                b = (v + move[d ^ 1]) * 4 + (d ^ 1)
                e = (v + move[3 - d]) * 4 + 3 - d
                if c == "A":
                    now.append(a)
                    after.append(b)
                    after.append(e)
                elif c == "B":
                    now.append(b)
                    after.append(a)
                    after.append(e)
                else:
                    now.append(e)
                    after.append(a)
                    after.append(b)
            now = after
            cost += 1
        out.append(cost - 1)
    print("\n".join(map(str, out)))


main()
