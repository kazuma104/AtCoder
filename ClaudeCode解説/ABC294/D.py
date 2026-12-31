import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    done = [False] * (N + 2)
    first = 1  # 受付に行っていない最小の番号
    out = []
    pos = 2
    while pos < len(data):
        t = data[pos]
        pos += 1
        if t == 2:
            done[data[pos]] = True
            pos += 1
        elif t == 3:
            while done[first]:
                first += 1
            out.append(first)
    print("\n".join(map(str, out)))


main()
