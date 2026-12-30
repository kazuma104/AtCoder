def main():
    S = input()
    box = set()
    stack = []
    for c in S:
        if c == ")":
            while True:
                x = stack.pop()
                if x == "(":
                    break
                box.discard(x)
        else:
            if c != "(":
                if c in box:
                    print("No")
                    return
                box.add(c)
            stack.append(c)
    print("Yes")


main()
