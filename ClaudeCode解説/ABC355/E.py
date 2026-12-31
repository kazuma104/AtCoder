def main():
    N, L, R = map(int, input().split())
    R += 1
    size = 1 << N
    before = [-1] * (size + 1)
    before[L] = L
    queue = [L]
    for v in queue:
        if v == R:
            break
        step = 1
        while step <= size and v % step == 0:
            for u in (v - step, v + step):
                if 0 <= u <= size and before[u] < 0:
                    before[u] = v
                    queue.append(u)
            step *= 2
    path = [R]
    while path[-1] != L:
        path.append(before[path[-1]])
    path.reverse()
    total = 0
    for a, b in zip(path, path[1:]):
        l, r = min(a, b), max(a, b)
        i = (r - l).bit_length() - 1
        print("?", i, l >> i, flush=True)
        x = int(input())
        total += x if a < b else -x
    print("!", total % 100, flush=True)


main()
