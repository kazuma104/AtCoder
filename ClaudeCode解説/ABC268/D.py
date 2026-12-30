import sys


def main():
    data = sys.stdin.read().split()
    N, M = int(data[0]), int(data[1])
    S = data[2:2 + N]
    used_names = set(data[2 + N:])
    extra = 16 - sum(map(len, S)) - (N - 1)  # 余分に入れられる _ の数

    def search(name, rest, extra):  # rest = まだ使っていない文字列
        if not rest:
            if len(name) >= 3 and name not in used_names:
                return name
            return None
        for i in range(len(rest)):
            others = rest[:i] + rest[i + 1:]
            if name == "":
                found = search(rest[i], others, extra)
                if found:
                    return found
            else:
                for k in range(extra + 1):
                    found = search(name + "_" * (k + 1) + rest[i], others, extra - k)
                    if found:
                        return found
        return None

    print(search("", S, extra) or -1)


main()
