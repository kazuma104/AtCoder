for _ in range(int(input())):
    N = int(input())
    segments = [tuple(map(int, input().split())) for _ in range(N)]
    g = [[0] * 101 for _ in range(101)]
    for l in range(99, 0, -1):
        inside = [(a, b) for a, b in segments if a >= l]
        for r in range(l + 1, 101):
            results = {g[l][a] ^ g[b][r] for a, b in inside if b <= r}
            value = 0
            while value in results:
                value += 1
            g[l][r] = value
    print("Alice" if g[1][100] else "Bob")
