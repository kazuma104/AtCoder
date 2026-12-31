N = int(input())
ok = {4 * a * b + 3 * a + 3 * b for a in range(1, 334) for b in range(1, 334)}
print(sum(int(s) not in ok for s in input().split()))
