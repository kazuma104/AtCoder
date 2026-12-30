K = int(input())
S = input()[:4]
T = input()[:4]


def score(hand):
    return sum(i * 10**hand.count(str(i)) for i in range(1, 10))


left = {c: K - (S + T).count(c) for c in "123456789"}
win = 0
for a in left:
    for b in left:
        if score(S + a) > score(T + b):
            win += left[a] * (left[b] - (a == b))
total = 9 * K - 8
print(win / (total * (total - 1)))
