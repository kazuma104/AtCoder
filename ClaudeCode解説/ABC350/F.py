def main():
    S = input()
    N = len(S)
    pair = [0] * N
    chars = list(S)
    stack = []
    for i, c in enumerate(S):
        if c == "(":
            stack.append(i)
        elif c == ")":
            j = stack.pop()
            pair[i], pair[j] = j, i
        elif len(stack) % 2 == 1:
            chars[i] = c.swapcase()
    out = []
    i = 0
    step = 1
    while i < N:
        if S[i] in "()":
            i = pair[i]
            step = -step
        else:
            out.append(chars[i])
        i += step
    print("".join(out))


main()
