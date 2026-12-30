import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    box = [set()] + [{c} for c in data[2:2 + N]]
    out = []
    for i in range(2 + N, 2 + N + 2 * Q, 2):
        a, b = data[i], data[i + 1]
        if len(box[a]) > len(box[b]):
            box[a], box[b] = box[b], box[a]
        box[b] |= box[a]
        box[a] = set()
        out.append(len(box[b]))
    print("\n".join(map(str, out)))


main()
