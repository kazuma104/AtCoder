N, x, y = map(int, input().split())
A = list(map(int, input().split()))


def possible(start, lengths, goal):
    now = {start}
    for a in lengths:
        now = {p + a for p in now} | {p - a for p in now}
    return goal in now


ok = possible(A[0], A[2::2], x) and possible(0, A[1::2], y)
print("Yes" if ok else "No")
