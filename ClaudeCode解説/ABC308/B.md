# ABC308 B - Default Price

[問題ページ](https://atcoder.jp/contests/abc308/tasks/abc308_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辞書にない場合の値**

## 問題の要約

N 皿の色 C_i と、M 種類の色 D_i の値段 P_i、それ以外の色の値段 P_0 があります。食べた皿の合計を求めてください。

## 考え方

色 → 値段の辞書を作ります。`price.get(色, P_0)` とすると、辞書にない色のときに P_0 が使われます。

## 小さい例で確認

入力
```text
3 2
red green blue
blue red
800 1600 2800
```

出力
```text
5200
```

2800 + 800 + 1600 です。

## コード

```python
N, M = map(int, input().split())
C = input().split()
D = input().split()
P = list(map(int, input().split()))
price = dict(zip(D, P[1:]))
print(sum(price.get(c, P[0]) for c in C))
```

計算量：O(N + M)

## 間違えやすいところ

- P の先頭は「それ以外」の値段なので、D とは 1 つずれます。

## 覚えておきたいこと

「なければこの値」は `辞書.get(鍵, 値)`。
