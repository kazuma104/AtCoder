import sys


def short(s):
    stack = []
    for c in s:
        if c == ")" and stack[-3:] == ["(", "x", "x"]:
            del stack[-3]
        else:
            stack.append(c)
    return stack


def main():
    data = sys.stdin.read().split()
    out = []
    for i in range(1, len(data), 2):
        out.append("Yes" if short(data[i]) == short(data[i + 1]) else "No")
    print("\n".join(out))


main()
