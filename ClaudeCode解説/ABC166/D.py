X = int(input())


def solve():
    for A in range(-130, 131):
        for B in range(-130, 131):
            if A**5 - B**5 == X:
                return A, B


print(*solve())
