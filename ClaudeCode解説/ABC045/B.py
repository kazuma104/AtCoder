cards = {name: list(input()) for name in "abc"}
now = "a"
while cards[now]:
    now = cards[now].pop(0)
print(now.upper())
