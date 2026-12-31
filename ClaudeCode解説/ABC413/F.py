import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, K = data[:3]
    w = W + 2
    # state: 0 = まだ、1 = 1 回見つかった、2 = 決まった（まわりの壁も 2 にする）
    state = bytearray((H + 2) * w)
    for i in range(H + 2):
        state[i * w] = state[i * w + w - 1] = 2
    for j in range(w):
        state[j] = state[(H + 1) * w + j] = 2
    now = []
    for r, c in zip(data[3::2], data[4::2]):
        state[r * w + c] = 2
        now.append(r * w + c)
    ans = 0
    d = 0
    while now:
        d += 1
        after = []
        for v in now:
            for u in (v - 1, v + 1, v - w, v + w):
                s = state[u]
                if s == 1:
                    state[u] = 2
                    after.append(u)
                elif s == 0:
                    state[u] = 1
        ans += d * len(after)
        now = after
    print(ans)


main()
