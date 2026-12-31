# ABC381 B - 1122 String

[問題ページ](https://atcoder.jp/contests/abc381/tasks/abc381_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2文字ずつ見る**

## 問題の要約

次を全部満たすなら `Yes`、違えば `No` を出力してください。

- 長さが偶数
- 1 と 2 文字目、3 と 4 文字目、… がそれぞれ同じ
- 出てくる文字は、どれもちょうど 2 回

## 考え方

3 つの条件をそのまま調べます。

## 小さい例で確認

入力
```text
aabbcc
```

出力
```text
Yes
```

2 つずつそろっています。

## コード

```python
S = input()
n = len(S)
ok = (n % 2 == 0
      and all(S[i] == S[i + 1] for i in range(0, n, 2))
      and all(S.count(c) == 2 for c in S))
print("Yes" if ok else "No")
```

計算量：O(|S|²)

## 間違えやすいところ

- `aaaa` は、a が 4 回なので `No` です。

## 覚えておきたいこと

`and` は左から調べ、**途中で False なら後ろは調べない**。だから、長さが奇数のときに範囲の外を見ずに済む。
