from collections import Counter

N = int(input())
A = list(map(int, input().split()))
count = Counter(A)
SIZE = max(A) + 1

bad = bytearray(SIZE)
for a in count:
    if bad[a]:  # もう印がある数の倍数には、印が付いている
        continue
    length = len(range(2 * a, SIZE, a))
    bad[2 * a::a] = b"\x01" * length

print(sum(1 for a, c in count.items() if c == 1 and not bad[a]))
