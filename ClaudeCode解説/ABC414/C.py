def main():
    A = int(input())
    N = int(input())
    ans = 0
    for h in range(1, 10**6):
        s = str(h)
        done = True
        for x in (int(s + s[-2::-1]) if h > 9 else h, int(s + s[::-1])):
            if x > N:
                continue
            done = False
            if x % A == 0:
                continue
            r = 0
            y = x
            while y > r:
                r = r * A + y % A
                y //= A
            if y == r or y == r // A:
                ans += x
        if done and len(s) > len(str(N)) // 2 + 1:
            break
    print(ans)


main()
