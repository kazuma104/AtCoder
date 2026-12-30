N, L, R = map(int, input().split())
A = list(map(int, input().split()))


def best(values, x):  # 最初の i 個の最小（先頭から何個かを x にできる）
    result = [0]
    for i, a in enumerate(values, 1):
        result.append(min(x * i, result[-1] + a))
    return result


left = best(A, L)
right = best(A[::-1], R)
print(min(left[i] + right[N - i] for i in range(N + 1)))
