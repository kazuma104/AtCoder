# ABC288 B - Qualification Contest

[問題ページ](https://atcoder.jp/contests/abc288/tasks/abc288_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：上位を取って並べる**

## 問題の要約

順位の順に N 人の名前があります。上位 K 人の名前を、辞書順に出力してください。

## 考え方

先頭の K 人を取り出してから、並べ替えます。

## 小さい例で確認

入力
```text
5 3
abc
aaaaa
xyz
a
def
```

出力
```text
aaaaa
abc
xyz
```

上位 3 人だけを並べます。

## コード

```python
N, K = map(int, input().split())
S = [input() for _ in range(N)]
for s in sorted(S[:K]):
    print(s)
```

計算量：O(N log N)

## 間違えやすいところ

- 並べてから K 人取ると、違う人が選ばれます。

## 覚えておきたいこと

「取る」と「並べる」の**順番**に注意する。
