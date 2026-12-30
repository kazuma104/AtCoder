import sys


def main():
    data = sys.stdin.read().split()
    for t in range(int(data[0])):
        N = int(data[1 + 2 * t])
        S = "0" + data[2 + 2 * t]
        ok = [False] * (1 << N)
        ok[0] = True
        for i in range(1, 1 << N):
            if S[i] == "0":
                for k in range(N):
                    if i >> k & 1 and ok[i ^ 1 << k]:
                        ok[i] = True
                        break
        print("Yes" if ok[-1] else "No")


main()
