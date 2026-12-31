N, X, Y, Z = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
total = [a + b for a, b in zip(A, B)]
passed = set()
for score, num in [(A, X), (B, Y), (total, Z)]:
    rest = [i for i in range(N) if i not in passed]
    rest.sort(key=lambda i: (-score[i], i))
    passed |= set(rest[:num])
for i in sorted(passed):
    print(i + 1)
