import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, X1 = data[:3]
    A, B, S, T = data[3::4], data[4::4], data[5::4], data[6::4]
    events = []
    for i in range(M):
        events.append((S[i], 1, i))  # 出発
        events.append((T[i], 0, i))  # 到着
    events.sort()
    late = [0] * (N + 1)
    X = [0] * M
    X[0] = X1
    for time, kind, i in events:
        if kind == 0:
            late[B[i]] = max(late[B[i]], time + X[i])
        elif i > 0:
            X[i] = max(0, late[A[i]] - time)
    print(*X[1:])


main()
