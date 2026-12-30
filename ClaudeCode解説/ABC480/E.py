from math import isqrt


def main():
    N = int(input())
    ans = 0
    first = isqrt(N // 2) + 1
    for n in range(3, 21):
        high = first  # d = high は、使えないか分からない上限
        a = 1
        while True:
            low = 0
            high += 1
            while high - low > 1:
                d = (low + high) // 2
                product = 1
                x = a
                for _ in range(n):
                    product *= x
                    if product > N:
                        break
                    x += d
                if product <= N:
                    low = d
                else:
                    high = d
            if low == 0:
                break
            ans += low
            high = low
            a += 1
    print(ans)


main()
