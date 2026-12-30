def main():
    N = int(input())
    S = input()
    count = [0] * (2 * N + 1)
    s = N  # マイナスにならないように、N から始める
    count[s] = 1
    less = 0
    ans = 0
    for c in S:
        if c == "A":
            less += count[s]
            s += 1
        elif c == "B":
            s -= 1
            less -= count[s]
        ans += less
        count[s] += 1
    print(ans)


main()
