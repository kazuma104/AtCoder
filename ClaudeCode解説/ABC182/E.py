import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
H, W, N, M = data[:4].tolist()
points = data[4:].reshape(-1, 2) - 1
bulb = np.zeros((H, W), dtype=bool)
block = np.zeros((H, W), dtype=bool)
bulb[points[:N, 0], points[:N, 1]] = True
block[points[N:, 0], points[N:, 1]] = True


def shine_down(bulb, block):
    # 上から下へ光を流す
    light = np.zeros_like(bulb)
    now = np.zeros(bulb.shape[1], dtype=bool)
    for i in range(len(bulb)):
        now = (now | bulb[i]) & ~block[i]
        light[i] = now
    return light


light = shine_down(bulb, block)
light |= shine_down(bulb[::-1], block[::-1])[::-1]  # 上下を逆に
light |= shine_down(bulb.T, block.T).T  # 縦と横を入れ替え
light |= shine_down(bulb.T[::-1], block.T[::-1])[::-1].T
print(int(light.sum()))
