import sys


def main():
    data = sys.stdin.read().split()
    N, Q = int(data[0]), int(data[1])
    color = ["a"] * N
    opened = [0] * N  # タイルがなくなった時刻（タイルがあれば -1）
    last, last_time = "a", -1
    for q in range(1, Q + 1):
        x = data[2 * q + 1]
        if data[2 * q] == "2":
            last, last_time = x, q
            continue
        x = int(x) - 1
        if opened[x] >= 0:
            if last_time > opened[x]:
                color[x] = last
            opened[x] = -1
        else:
            opened[x] = q
    for x in range(N):
        if 0 <= opened[x] < last_time:
            color[x] = last
    print("".join(color))


main()
