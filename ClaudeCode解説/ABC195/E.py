N = int(input())
S = input()
X = input()
win = {0}
for s, x in zip(reversed(S), reversed(X)):
    before = set()
    for r in range(7):
        a = r * 10 % 7 in win
        b = (r * 10 + int(s)) % 7 in win
        if (a or b) if x == "T" else (a and b):
            before.add(r)
    win = before
print("Takahashi" if 0 in win else "Aoki")
