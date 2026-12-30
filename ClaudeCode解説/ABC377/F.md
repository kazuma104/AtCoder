# ABC377 F - Avoid Queen Attack

[問題ページ](https://atcoder.jp/contests/abc377/tasks/abc377_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行と列を引いてから、斜めの線を1本ずつ引く**

## 問題の要約

N×N のマスに M 個のクイーン（縦・横・斜めに取れるコマ）があります。どのコマにも取られない空マスは何個ありますか。

- N ≤ 10^9、M ≤ 1000

## 考え方

使われている行・列・2方向の斜めの線は、それぞれ多くても 1000 本です。

1. 使われていない行の数 × 使われていない列の数。これが、行と列だけを考えたときの残り
2. 右下がりの斜めの線（`i − j` が同じ）を1本ずつ引く。その線のマスのうち、使われた行や列の上にあるマスは、もう引いてあるので除く
3. 左下がりの斜めの線（`i + j` が同じ）も1本ずつ引く。今度は、使われた行・列に加えて、2 の線との交点も除く

線の上のマスは、行の番号 i で表せます。「除くマス」の i を集合に入れて、その個数を数えます。1本について 3000 個以下なので、全部で 500万回くらいです。

左下がりの線 `i + j = s` と、右下がりの線 `i − j = d` の交点は、`i = (s + d) ÷ 2` で、割り切れるときだけマスになります。

## 小さい例で確認

入力
```text
8 1
1 1
```

出力
```text
42
```

7 × 7 = 49 から、斜めの線の残り 7 マスを引いて 42 です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
a, b = data[2::2], data[3::2]
rows, cols = np.unique(a), np.unique(b)
down, up = np.unique(a - b), np.unique(a + b)
ans = (N - len(rows)) * (N - len(cols))


def rest(low, high, *cuts):  # low 〜 high のうち、cuts にないものの個数
    i = np.concatenate(cuts)
    i = np.unique(i[(low <= i) & (i <= high)])
    return high - low + 1 - len(i)


for d in down.tolist():  # i - j = d
    ans -= rest(max(1, 1 + d), min(N, N + d), rows, cols + d)
for s in up.tolist():  # i + j = s
    t = s + down
    cross = t[t % 2 == 0] // 2
    ans -= rest(max(1, s - N), min(N, s - 1), rows, s - cols, cross)
print(ans)
```

計算量：O(M² log M)

## 間違えやすいところ

- 線の交点が、3本以上重なることもあります。集合にして、同じマスを1回だけ数えます。

## 覚えておきたいこと

線の重なりは、**1本ずつ、まだ引いていないマスだけを引く**。
