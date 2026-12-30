N = int(input())
A = sorted(map(int, input().split()))


def check(L):
    B = [a for a in A if a != L]
    return len(B) % 2 == 0 and all(x + y == L for x, y in zip(B, reversed(B)))


print(*[L for L in (A[-1], A[-1] + A[0]) if check(L)])
