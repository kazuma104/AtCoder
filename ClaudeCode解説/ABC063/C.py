N = int(input())
s = [int(input()) for _ in range(N)]

total = sum(s)
if total % 10 != 0:
    print(total)
else:
    others = [x for x in s if x % 10 != 0]
    print(total - min(others) if others else 0)
