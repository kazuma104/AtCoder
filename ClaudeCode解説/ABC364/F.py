import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    queries = sorted(zip(data[4::3], data[2::3], data[3::3]))
    next_ = list(range(N + 1))  # j 以上で、右とつながっていない最初の場所
    total = 0
    joined = 0
    for c, l, r in queries:
        total += c
        j = l
        while True:
            while next_[j] != j:
                next_[j] = next_[next_[j]]
                j = next_[j]
            if j >= r:
                break
            next_[j] = j + 1  # j と j+1 をつなぐ
            total += c
            joined += 1
    print(total if joined == N - 1 else -1)


main()
