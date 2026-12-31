import sys


def main():
    out = []
    for S in sys.stdin.read().split()[1:]:
        n = len(S)
        letters = sorted(set(S), key=S.count, reverse=True)
        if S.count(letters[0]) > (n + 1) // 2:
            out.append("No")
            continue
        line = "".join([c * S.count(c) for c in letters])
        ans = [""] * n
        half = (n + 1) // 2
        ans[::2] = line[:half]
        ans[1::2] = line[half:]
        out.append("Yes")
        out.append("".join(ans))
    print("\n".join(out))


main()
