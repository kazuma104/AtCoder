# ABC073 C - Write and Erase

[問題ページ](https://atcoder.jp/contests/abc073/tasks/abc073_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：集合**

## 問題の要約

言われた数が紙に書いてあれば消し、なければ書く、を N 回行います。最後に紙に残る数の個数を求めてください。

- N ≤ 10^5

## 考え方

紙を**集合**（`set`）で表します。数が入っているか調べるのも、追加・削除も一瞬です。

リストで「入っているか」を調べると、毎回全部を見るので、最大 10^10 回かかって間に合いません。

## 小さい例で確認

入力
```text
4
3
5
3
7
```

出力
```text
2
```

3を書く、5を書く、3を消す、7を書く。残るのは 5 と 7 です。

## コード

```python
N = int(input())
paper = set()
for _ in range(N):
    a = int(input())
    if a in paper:
        paper.remove(a)
    else:
        paper.add(a)
print(len(paper))
```

計算量：O(N)

## 間違えやすいところ

- `paper = {}` は集合ではなく、空の辞書になります。`set()` を使います。

## 覚えておきたいこと

「入っているか」を何度も調べるなら **`set`**。
