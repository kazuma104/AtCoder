import sys


def main():
    data = sys.stdin.read().split()
    p = 1
    out = []
    for _ in range(int(data[0])):
        N = int(data[p])
        S = data[p + 1]
        X = list(map(int, data[p + 2:p + 2 + N]))
        Y = [0] + list(map(int, data[p + 2 + N:p + 1 + 2 * N]))
        p += 1 + 2 * N
        sun = rain = 0
        for i in range(N):
            sun, rain = max(sun, rain + Y[i]), max(sun, rain)
            if S[i] == "S":
                rain -= X[i]
            else:
                sun -= X[i]
        out.append(max(sun, rain))
    print("\n".join(map(str, out)))


main()
