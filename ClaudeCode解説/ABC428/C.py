import sys


def main():
    data = sys.stdin.read().split()
    depth = [0]
    low = [0]
    out = []
    p = 1
    for _ in range(int(data[0])):
        if data[p] == "1":
            d = depth[-1] + (1 if data[p + 1] == "(" else -1)
            depth.append(d)
            low.append(min(low[-1], d))
            p += 2
        else:
            depth.pop()
            low.pop()
            p += 1
        out.append("Yes" if depth[-1] == 0 and low[-1] == 0 else "No")
    print("\n".join(out))


main()
