def solve(group, bit):
    if bit < 0:
        return 0
    zero = [a for a in group if a >> bit & 1 == 0]
    one = [a for a in group if a >> bit & 1]
    if not zero or not one:
        return solve(group, bit - 1)
    return (1 << bit) + min(solve(zero, bit - 1), solve(one, bit - 1))


N = int(input())
A = list(set(map(int, input().split())))  # 同じ数は 1 つでよい
print(solve(A, 29))
