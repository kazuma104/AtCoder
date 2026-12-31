import sys
import numpy as np


def main():
    data = sys.stdin.buffer.read().split()
    N = int(data[0])
    dp = np.zeros(N + 1, dtype=np.int64)
    for row in data[1:]:
        black = (np.frombuffer(row, dtype=np.uint8) == 35).astype(np.int64)
        left = np.concatenate(([0], np.cumsum(black)))  # 左 k 個の中の黒
        total = int(left[N])
        white = (N - np.arange(N + 1)) - (total - left)  # 残りの中の白
        dp = np.minimum.accumulate(dp[::-1])[::-1] + left + white
    print(int(dp.min()))


main()
