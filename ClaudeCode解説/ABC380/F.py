import sys
sys.setrecursionlimit(10**6)


def main():
    N, M, L = map(int, input().split())
    cards = []
    for who, n in enumerate((N, M, L)):
        cards += [(x, who) for x in map(int, input().split())]
    cards.sort()
    T = N + M + L
    full = (1 << T) - 1
    hands = [0, 0, 0]
    for i, (x, who) in enumerate(cards):
        hands[who] |= 1 << i
    # smaller[i] = i より小さいカードの集合
    smaller = [sum(1 << j for j in range(T) if cards[j][0] < cards[i][0]) for i in range(T)]
    memo = {}

    def win(me, you):
        key = me << T | you
        if key in memo:
            return memo[key]
        field = full ^ me ^ you
        result = False
        rest = me
        while rest and not result:
            low = rest & -rest
            rest ^= low
            after = me ^ low
            if not win(you, after):  # もらわない
                result = True
                break
            get = field & smaller[low.bit_length() - 1]
            while get:
                j = get & -get
                get ^= j
                if not win(you, after | j):
                    result = True
                    break
        memo[key] = result
        return result

    print("Takahashi" if win(hands[0], hands[1]) else "Aoki")


main()
