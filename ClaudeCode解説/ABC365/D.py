N = int(input())
S = input()
NONE = -10**9
win = {"R": "P", "P": "S", "S": "R"}  # それに勝つ手
dp = {"R": 0, "P": 0, "S": 0}
for i, s in enumerate(S):
    new = {"R": NONE, "P": NONE, "S": NONE}
    for hand, point in ((s, 0), (win[s], 1)):
        new[hand] = point + max(x for h, x in dp.items() if h != hand)
    dp = new
print(max(dp.values()))
