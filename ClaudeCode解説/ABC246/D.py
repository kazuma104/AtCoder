def main():
    N = int(input())
    best = 10**30
    b = 10**6
    for a in range(10**6 + 1):
        while b >= 0:
            x = a * a * a + a * a * b + a * b * b + b * b * b
            if x < N:
                break
            if x < best:
                best = x
            b -= 1
    print(best)


main()
