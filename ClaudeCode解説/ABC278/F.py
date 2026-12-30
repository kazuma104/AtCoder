from functools import lru_cache

N = int(input())
S = [input() for _ in range(N)]


@lru_cache(maxsize=None)
def win(used, last):
    for i in range(N):
        if used >> i & 1 == 0 and (last == "" or S[i][0] == last):
            if not win(used | 1 << i, S[i][-1]):
                return True
    return False


print("First" if win(0, "") else "Second")
