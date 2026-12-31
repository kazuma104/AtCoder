import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    L = [x - 1 for x in data[2 + N::2]]
    R = data[3 + N::2]
    width = max(1, int(N / Q**0.5))

    def key(q):
        block = L[q] // width
        return (block, R[q] if block % 2 == 0 else -R[q])

    count = [0] * (max(A) + 1)
    ans = [0] * Q
    l = r = 0  # 今の区間は [l, r)
    now = 0
    for q in sorted(range(Q), key=key):
        goal_l, goal_r = L[q], R[q]
        while l > goal_l:
            l -= 1
            c = count[A[l]]
            now += c * (c - 1) // 2
            count[A[l]] = c + 1
        while r < goal_r:
            c = count[A[r]]
            now += c * (c - 1) // 2
            count[A[r]] = c + 1
            r += 1
        while l < goal_l:
            c = count[A[l]] - 1
            now -= c * (c - 1) // 2
            count[A[l]] = c
            l += 1
        while r > goal_r:
            r -= 1
            c = count[A[r]] - 1
            now -= c * (c - 1) // 2
            count[A[r]] = c
        ans[q] = now
    print("\n".join(map(str, ans)))


main()
