N = int(input())
A = list(map(int, input().split()))

negative = sum(1 for a in A if a < 0)
absolute = [abs(a) for a in A]
ans = sum(absolute)
if negative % 2 == 1:
    ans -= 2 * min(absolute)
print(ans)
