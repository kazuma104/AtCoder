# ABC447 B - mpp

[問題ページ](https://atcoder.jp/contests/abc447/tasks/abc447_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番多い文字を消す**

## 問題の要約

文字列から、一番多く出る文字を（同じ個数なら全部）取り除いて出力してください。

## 考え方

文字ごとの個数を数え、最大の個数 m を求めます。個数が m でない文字だけを、順番のまま残します。

## 小さい例で確認

入力
```text
mississippi
```

出力
```text
mpp
```

i と s が 4 個ずつです。

## コード

```python
S = input()
m = max(S.count(c) for c in S)
print("".join(c for c in S if S.count(c) != m))
```

計算量：O(|S|²)

## 間違えやすいところ

- 消していく途中の文字列で数え直してはいけません。

## 覚えておきたいこと

取り除く ＝ **残すものを選んでつなげる**。
