import sys
import random
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
rand = {x: random.getrandbits(60) for x in set(A + B)}


def prefix_hash(values):
    seen = set()
    result = [0]
    h = 0
    for x in values:
        if x not in seen:
            seen.add(x)
            h ^= rand[x]
        result.append(h)
    return result


hash_a = prefix_hash(A)
hash_b = prefix_hash(B)
for _ in range(int(input())):
    x, y = map(int, input().split())
    print("Yes" if hash_a[x] == hash_b[y] else "No")
