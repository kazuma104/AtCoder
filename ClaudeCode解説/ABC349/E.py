from functools import lru_cache

A = []
for _ in range(3):
    A += map(int, input().split())
lines = [0b111, 0b111000, 0b111000000, 0b1001001, 0b10010010, 0b100100100, 0b100010001, 0b1010100]


def score(cells):
    return sum(A[i] for i in range(9) if cells >> i & 1)


@lru_cache(maxsize=None)
def win(me, you):  # me の番のとき、me が勝てるか
    if any(you & line == line for line in lines):
        return False
    if me | you == 511:
        return score(me) > score(you)
    for i in range(9):
        if not (me | you) >> i & 1:
            if not win(you, me | 1 << i):
                return True
    return False


print("Takahashi" if win(0, 0) else "Aoki")
