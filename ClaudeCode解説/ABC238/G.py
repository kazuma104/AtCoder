import sys
import random


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    MAX = 10**6
    smallest = list(range(MAX + 1))  # 一番小さい素因数
    for p in range(2, 1001):
        if smallest[p] == p:
            for q in range(p * p, MAX + 1, p):
                if smallest[q] == q:
                    smallest[q] = p

    rand = {}  # 素数ごとのランダムな数
    count = {}  # 素数ごとの、個数を 3 で割った余り
    value = 0
    state = [0]
    for a in A:
        while a > 1:
            p = smallest[a]
            a //= p
            if p not in rand:
                rand[p] = random.getrandbits(60)
                count[p] = 0
            if count[p] == 2:
                count[p] = 0
                value -= 2 * rand[p]
            else:
                count[p] += 1
                value += rand[p]
        state.append(value)

    out = []
    for i in range(2 + N, 2 + N + 2 * Q, 2):
        out.append("Yes" if state[data[i] - 1] == state[data[i + 1]] else "No")
    print("\n".join(out))


main()
