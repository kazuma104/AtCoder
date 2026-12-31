def main():
    N = int(input())
    low = [10] * N  # 余りごとの、最後の数字の最小
    rem, digit, parent = [], [], []
    for d in range(1, 10):
        r = d % N
        if d < low[r]:
            low[r] = d
            rem.append(r)
            digit.append(d)
            parent.append(-1)
    i = 0
    while i < len(rem):
        if rem[i] == 0:
            ans = []
            while i >= 0:
                ans.append(str(digit[i]))
                i = parent[i]
            print("".join(reversed(ans)))
            return
        x = rem[i] * 10
        for d in range(digit[i], 10):
            r = (x + d) % N
            if d < low[r]:
                low[r] = d
                rem.append(r)
                digit.append(d)
                parent.append(i)
        i += 1
    print(-1)


main()
