import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    where = [[] for _ in range(M + 1)]
    for i in range(N):
        where[data[2 + 2 * i]].append(i)
        where[data[3 + 2 * i]].append(i)
    times = [0] * N
    covered = 0
    diff = [0] * (M + 2)
    r = 0  # l 〜 r を含んでいる
    for l in range(1, M + 1):
        while r < M and covered < N:
            r += 1
            for i in where[r]:
                if times[i] == 0:
                    covered += 1
                times[i] += 1
        if covered < N:
            break
        diff[r - l + 1] += 1
        diff[M - l + 2] -= 1
        for i in where[l]:  # l を外す
            times[i] -= 1
            if times[i] == 0:
                covered -= 1
    ans = []
    now = 0
    for k in range(1, M + 1):
        now += diff[k]
        ans.append(now)
    print(*ans)


main()
