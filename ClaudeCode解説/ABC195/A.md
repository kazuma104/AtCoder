# ABC195 A - Health M Death

[問題ページ](https://atcoder.jp/contests/abc195/tasks/abc195_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：倍数か**

## 問題の要約

モンスターの体力 H が M の倍数なら `Yes`、違えば `No` を出力してください。

## 考え方

`H % M == 0` を調べます。

## 小さい例で確認

入力
```text
10 120
```

出力
```text
Yes
```

120 = 10 × 12 です。

## コード

```python
M, H = map(int, input().split())
print("Yes" if H % M == 0 else "No")
```

計算量：O(1)

## 間違えやすいところ

- 入力の順番は M が先です。

## 覚えておきたいこと

倍数かどうかは余りが 0 か。
