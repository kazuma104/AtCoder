N = int(input())
if N == 1:
    print(0)
else:
    N -= 1
    d = 1
    while True:
        h = (d + 1) // 2
        count = 9 * 10 ** (h - 1)
        if N <= count:
            break
        N -= count
        d += 1
    front = str(10 ** (h - 1) + N - 1)
    back = front[::-1]
    print(front + (back[1:] if d % 2 == 1 else back))
