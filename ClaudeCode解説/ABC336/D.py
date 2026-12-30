N = int(input())
A = list(map(int, input().split()))


def climb(values):
    result = []
    x = 0
    for a in values:
        x = min(x + 1, a)
        result.append(x)
    return result


left = climb(A)
right = climb(A[::-1])[::-1]
print(max(min(a, b) for a, b in zip(left, right)))
