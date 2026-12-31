# ABC248 F - Keep Connect

[問題ページ](https://atcoder.jp/contests/abc248/tasks/abc248_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1列ずつ、つながり方を状態にする**

## 問題の要約

はしごの形のグラフ（上下2段、N 列、辺は 3N−2 本）から、ちょうど i 本の辺を取り除いてもつながったままの方法は何通りですか。i = 1〜N−1 について求めてください（P で割った余り）。

- N ≤ 3000

## 考え方

左の列から1列ずつ加えていきます。覚えておくのは、「一番右の列の上と下が、今までの部分で**つながっているか**」だけです。

- `join[k]` = k 本取り除いて、全部つながっている
- `split[k]` = k 本取り除いて、上のかたまりと下のかたまりの2つに分かれている（後で縦の辺でつなぐ）

次の列には、上の横・下の横・縦の3本の辺があります。

**join から**

- 3本とも残す（1通り）、どれか1本を取り除く（3通り）→ join
- 縦と、横の片方を取り除く（2通り、2本）→ split（新しい頂点の1つが離れる）

**split から**（横は2本とも必要）

- 縦を残す → join
- 縦を取り除く（1本）→ split

最後の join が答えです。numpy で k の方向をまとめて計算します。

## 小さい例で確認

入力
```text
2 998244353
```

出力
```text
4
```

四角形の4本の辺から、どの1本を取り除いてもつながっています。

## コード

```python
import numpy as np

N, P = map(int, input().split())
join = np.zeros(N + 2, dtype=np.int64)
split = np.zeros(N + 2, dtype=np.int64)
join[0] = 1
split[1] = 1
for _ in range(N - 1):
    new_join = join + split
    new_join[1:] += 3 * join[:-1]
    new_split = np.zeros_like(split)
    new_split[1:] += split[:-1]
    new_split[2:] += 2 * join[:-2]
    join = new_join % P
    split = new_split % P
print(*join[1:N].tolist())
```

計算量：O(N²)

## 間違えやすいところ

- 横の辺を2本とも取り除くと、左と右がもうつながらないので、数えてはいけません。

## 覚えておきたいこと

細長いグラフは、**端の頂点のつながり方**を状態にして1列ずつ進める。
