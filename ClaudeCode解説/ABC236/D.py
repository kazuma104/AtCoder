def main():
    N = int(input())
    A = [[0] * (i + 1) + list(map(int, input().split())) for i in range(2 * N - 1)]

    def search(rest, value):
        # rest は残っている人（番号の小さい順）
        first = A[rest[0]]
        if len(rest) == 2:
            return value ^ first[rest[1]]
        best = 0
        for k in range(1, len(rest)):
            x = search(rest[1:k] + rest[k + 1:], value ^ first[rest[k]])
            if x > best:
                best = x
        return best

    print(search(list(range(2 * N)), 0))


main()
