def kinds(A):  # 先頭から 1 個、2 個、… の種類数
    seen = set()
    result = []
    for a in A:
        seen.add(a)
        result.append(len(seen))
    return result


N = int(input())
A = list(map(int, input().split()))
left = kinds(A)
right = kinds(A[::-1])[::-1]  # right[i] = i 番目から最後までの種類数
print(max(left[i] + right[i + 1] for i in range(N - 1)))
