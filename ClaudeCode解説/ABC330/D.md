# ABC330 D - Counting Ls

[問題ページ](https://atcoder.jp/contests/abc330/tasks/abc330_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：角のマスを決めて、行と列の個数を掛ける**

## 問題の要約

N×N のマスの一部に o があります。「3つの o で、ちょうど2つが同じ行、ちょうど2つが同じ列」となる組は何通りですか。

- N ≤ 2000

## 考え方

条件に合う3つは、L 字の形になります。L 字の**角**のマスは、同じ行にもう1つ、同じ列にもう1つの o があるマスで、1つの組に1つだけあります。

だから、角の o を決めると、

```
（その行のほかの o の個数） × （その列のほかの o の個数）
```

通りです。行ごとと列ごとの o の個数を先に数えておき、全部の o について足します。

## 小さい例で確認

入力
```text
3
ooo
oxx
xxo
```

出力
```text
4
```

角は左上（2 × 1）と右上（2 × 1）です。

## コード

```python
N = int(input())
S = [input() for _ in range(N)]
row = [s.count("o") for s in S]
col = [c.count("o") for c in zip(*S)]
ans = 0
for i in range(N):
    r = row[i] - 1
    if r > 0:
        ans += r * sum(col[j] - 1 for j, c in enumerate(S[i]) if c == "o")
print(ans)
```

計算量：O(N²)

## 間違えやすいところ

- 自分自身を引くのを忘れないようにします。

## 覚えておきたいこと

3つの組は、**特別な1つ（角）**を決めて、残りを掛け算で数える。
