H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]


def search(i, j, seen):
    if i == H or j == W or A[i][j] in seen:
        return 0
    if i == H - 1 and j == W - 1:
        return 1
    seen.add(A[i][j])
    count = search(i + 1, j, seen) + search(i, j + 1, seen)
    seen.discard(A[i][j])
    return count


print(search(0, 0, set()))
