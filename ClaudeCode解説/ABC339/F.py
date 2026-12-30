import sys
import random


def main():
    data = sys.stdin.read().split()
    sys.set_int_max_str_digits(0)
    # 素数でなくても、大きなランダムな数なら、たまたま一致する確率はとても低い
    P = random.randrange(10**24, 10**25) * 2 + 1
    A = [int(x) % P for x in data[1:]]
    count = {}
    for a in A:
        count[a] = count.get(a, 0) + 1
    ans = 0
    n = len(A)
    for i in range(n):
        a = A[i]
        ans += count.get(a * a % P, 0)
        for j in range(i + 1, n):
            c = a * A[j] % P
            if c in count:
                ans += 2 * count[c]
    print(ans)


main()
