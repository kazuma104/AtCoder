N = int(input())
cards = [1, 2, 3, 4, 5, 6]

for i in range(N % 30):  # 30回で元に戻る
    p = i % 5
    cards[p], cards[p + 1] = cards[p + 1], cards[p]

print("".join(map(str, cards)))
