# ABC465 A - Supermajority

[問題ページ](https://atcoder.jp/contests/abc465/tasks/abc465_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：分母を払う**

## 問題の要約

`A > B × 2/3` なら `Yes`、違えば `No` を出力してください。

## 考え方

両方に 3 を掛けて、`3A > 2B` を調べます。

## 小さい例で確認

入力
```text
2 3
```

出力
```text
No
```

6 と 6 で等しいです。

## コード

```python
A, B = map(int, input().split())
print("Yes" if 3 * A > 2 * B else "No")
```

計算量：O(1)

## 間違えやすいところ

- 小数で計算すると、ちょうど等しいときに間違えることがあります。

## 覚えておきたいこと

分数の比較は**分母を払う**。
