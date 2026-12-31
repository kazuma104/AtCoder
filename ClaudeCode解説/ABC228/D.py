import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = 1 << 20
    A = [-1] * N
    next_ = list(range(N))
    out = []
    for i in range(1, len(data), 2):
        t, x = data[i], data[i + 1]
        h = x % N
        if t == 1:
            while next_[h] != h:
                next_[h] = next_[next_[h]]  # 短くつなぎ変える
                h = next_[h]
            A[h] = x
            next_[h] = (h + 1) % N
        else:
            out.append(A[h])
    print("\n".join(map(str, out)))


main()
