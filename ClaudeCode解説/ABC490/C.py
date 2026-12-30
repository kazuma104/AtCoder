W = int(input())
S = input()
T = input()
none, up, down = 0, -1, -1
for a, b in zip(S, T):
    none, up, down = (
        max(none, up, down),
        max(none, down) + 1 if a == "." else -1,
        max(none, up) + 1 if b == "." else -1,
    )
print(max(none, up, down))
