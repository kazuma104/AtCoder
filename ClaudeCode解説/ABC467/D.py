import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    for i in range(1, len(data), 8):
        px, py, qx, qy, rx, ry, sx, sy = data[i:i + 8]
        ax, ay = qx - px, qy - py
        bx, by = sx - rx, sy - ry
        if ax * by - ay * bx != 0:
            print("Yes")
            continue
        mx, my = px + qx - rx - sx, py + qy - ry - sy
        print("Yes" if ax * mx + ay * my == 0 else "No")


main()
