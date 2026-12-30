import numpy as np

H, W, N = map(int, input().split())
T = input()
land = np.array([list(input()) for _ in range(H)]) == "."
move = {"L": (0, -1), "R": (0, 1), "U": (-1, 0), "D": (1, 0)}
ok = land
for c in T:
    ok = np.roll(ok, move[c], axis=(0, 1)) & land
print(np.count_nonzero(ok))
