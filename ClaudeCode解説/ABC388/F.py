import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, M, A, B = data[:4]
    bad = list(zip(data[4::2], data[5::2]))
    if A == B:
        ok = (N - 1) % A == 0
        for l, r in bad:
            # l 以上で、1 + A の倍数、の最小のマス
            if l + (1 - l) % A <= r:
                ok = False
        print("Yes" if ok else "No")
        return
    full = (1 << B) - 1
    can = full ^ (1 << A - 1) - 1  # A 〜 B マス前を取り出す
    state = 1  # 0 番目のビットが、今のマス
    x = 1
    for l, r in bad + [(N + 1, N + 1)]:
        while x < l - 1 and state != full:
            state = state << 1 & full | (state & can != 0)
            x += 1
        x = r
        state = state << min(r - l + 1, B) & full
        if state == 0:
            break
    # 最後は N+1 を悪いマスとして 1 つずらしたので、1 つ前のビットが N
    print("Yes" if state >> 1 & 1 else "No")


main()
