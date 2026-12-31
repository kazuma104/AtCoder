import sys


def main():
    data = sys.stdin.read().split()
    Q = int(data[0])
    parent = [0]
    value = [-1]  # 頂点が表す数列の、最後の数
    note = {}
    now = 0
    out = []
    pos = 1
    for _ in range(Q):
        command = data[pos]
        if command == "DELETE":
            now = parent[now]
            pos += 1
        else:
            x = data[pos + 1]
            pos += 2
            if command == "ADD":
                parent.append(now)
                value.append(x)
                now = len(value) - 1
            elif command == "SAVE":
                note[x] = now
            else:
                now = note.get(x, 0)
        out.append(value[now])
    print(*out)


main()
