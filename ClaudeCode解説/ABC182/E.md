# ABC182 E - Akari

[問題ページ](https://atcoder.jp/contests/abc182/tasks/abc182_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：4方向に光を流す**

## 問題の要約

H×W のマス目に電球とブロックがあります。電球は上下左右に、ブロックに当たるまで光を出します。光の届くマスの数を求めてください。

- H, W ≤ 1500、電球 ≤ 5×10^5

## 考え方

電球ごとに光を伸ばすと、同じマスを何度も通って遅くなります。そこで、**方向ごとに1回だけ**マス目全体を見ます。

右向きの光なら、左の列から順に、

- 電球がある → 光っている
- ブロックがある → 消える
- どちらでもない → 左隣と同じ

とすれば、全部のマスで「右向きの光があるか」が分かります。4方向で同じことをして、どれか1つでも光っているマスを数えます。

numpy で1行（1列）ずつまとめて計算します。

## 小さい例で確認

入力
```text
2 3 1 1
1 1
1 3
```

出力
```text
3
```

(1,1), (1,2), (2,1) の3マスです。

## コード

```python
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
```

計算量：O(HW + N + M)

## 間違えやすいところ

- 電球のあるマス自身も光っています。

## 覚えておきたいこと

同じ方向の光は、**1回の通り道でまとめて**計算する。
