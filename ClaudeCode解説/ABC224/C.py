def main():
    N = int(input())
    P = [tuple(map(int, input().split())) for _ in range(N)]
    count = 0
    for i in range(N):
        x, y = P[i]
        vectors = [(a - x, b - y) for a, b in P[i + 1:]]
        for j in range(len(vectors)):
            a, b = vectors[j]
            for c, d in vectors[j + 1:]:
                if a * d != b * c:
                    count += 1
    print(count)


main()
