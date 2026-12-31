# ABC322 B - Prefix and Suffix

[問題ページ](https://atcoder.jp/contests/abc322/tasks/abc322_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：先頭と後ろの判定**

## 問題の要約

文字列 S が T の先頭と後ろの、両方と一致すれば 0、先頭だけなら 1、後ろだけなら 2、どちらでもなければ 3 を出力してください。

## 考え方

`startswith` と `endswith` で 2 つを調べます。先頭と一致しないと 2 点、後ろと一致しないと 1 点と考えると、合計がそのまま答えになります。

## 小さい例で確認

入力
```text
3 7
abc
abcdefg
```

出力
```text
1
```

先頭だけ一致します。

## コード

```python
N, M = map(int, input().split())
S = input()
T = input()
print((not T.startswith(S)) * 2 + (not T.endswith(S)))
```

計算量：O(N)

## 間違えやすいところ

- 1 と 2 のどちらが先頭か、間違えないようにします。

## 覚えておきたいこと

2 つのはい・いいえは、**2 と 1 の重みで 0〜3** にまとめられる。
