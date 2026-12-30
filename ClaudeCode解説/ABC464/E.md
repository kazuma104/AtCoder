# ABC464 E - Fill-Rect Query

[問題ページ](https://atcoder.jp/contests/abc464/tasks/abc464_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：逆から見て、最後にそのマスを塗った操作を求める**

## 問題の要約

H×W のマス目は、最初は全部 A です。「左上のマスから (R, C) までの長方形を、文字 X で上書きする」操作を Q 回行った後の、マス目を出力してください。

- H×W ≤ 10^6、Q ≤ 2×10^5

## 考え方

マス (i, j) の文字は、そのマスを含む**最後の操作**で決まります。操作の長方形は、必ず左上のマスから始まるので、(i, j) を含むのは、`R ≥ i` かつ `C ≥ j` の操作です。

マス (R, C) に、操作の番号を書いておきます（同じ場所なら新しい方）。すると、マス (i, j) の最後の操作は、「(i, j) から**右下の部分にある番号の最大**」です。

これは、下から上へ、右から左へ、最大を伝えていけば求まります（2次元の累積和の、最大版）。numpy の `maximum.accumulate` でまとめて計算します。

## 小さい例で確認

入力
```text
2 3 3
2 2 B
1 3 C
2 1 D
```

出力
```text
DCC
DBA
```

マス (1, 1) は 3 番目、(2, 2) は 1 番目の操作が最後です。

## コード

```python
import sys
import numpy as np

data = sys.stdin.buffer.read().split()
H, W, Q = int(data[0]), int(data[1]), int(data[2])
last = np.zeros((H, W), dtype=np.int64)
R = np.array(data[3::3], dtype=np.int64) - 1
C = np.array(data[4::3], dtype=np.int64) - 1
np.maximum.at(last, (R, C), np.arange(1, Q + 1))
last = np.maximum.accumulate(last[::-1], axis=0)[::-1]
last = np.maximum.accumulate(last[:, ::-1], axis=1)[:, ::-1]
letters = np.frombuffer(b"A" + b"".join(data[5::3]), dtype=np.uint8)
for row in letters[last]:
    print(row.tobytes().decode())
```

計算量：O(H W + Q)

## 間違えやすいところ

- 操作の番号は 1 から始め、0 を「一度も塗られていない（A）」とします。

## 覚えておきたいこと

上書きは**最後の操作だけ**を求める。左上から始まる長方形なら、右下の最大。
