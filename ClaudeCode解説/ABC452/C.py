import sys


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    ribs = [(int(data[1 + 2 * i]), int(data[2 + 2 * i]) - 1) for i in range(N)]
    words = data[2 + 2 * N:]
    usable = [{s[b] for s in words if len(s) == a} for a, b in ribs]
    for s in words:
        ok = len(s) == N and all(c in u for c, u in zip(s, usable))
        print("Yes" if ok else "No")


main()
