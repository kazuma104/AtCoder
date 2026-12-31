import numpy as np

H, W = map(int, input().split())
free = np.array([[c == "." for c in input()] for _ in range(H)], dtype=np.int32)


def from_top(a):
    # 上に向かって何マス続いているか
    result = a.copy()
    for i in range(1, len(a)):
        result[i] = (result[i - 1] + 1) * a[i]
    return result


up = from_top(free)
down = from_top(free[::-1])[::-1]  # 上下を逆にして計算し、戻す
left = from_top(free.T).T  # 縦と横を入れ替える
right = from_top(free.T[::-1])[::-1].T
print(int((up + down + left + right).max()) - 3)
