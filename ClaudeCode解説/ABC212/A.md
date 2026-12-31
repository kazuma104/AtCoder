# ABC212 A - Alloy

[問題ページ](https://atcoder.jp/contests/abc212/tasks/abc212_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：0 かどうかで分ける**

## 問題の要約

金 A グラムと銀 B グラムを混ぜます。金だけなら `Gold`、銀だけなら `Silver`、両方なら `Alloy` を出力してください。

## 考え方

B = 0 なら金だけ、A = 0 なら銀だけ、それ以外は両方です。両方 0 のことはありません。

## 小さい例で確認

入力
```text
50 50
```

出力
```text
Alloy
```

両方あります。

## コード

```python
A, B = map(int, input().split())
if B == 0:
    print("Gold")
elif A == 0:
    print("Silver")
else:
    print("Alloy")
```

計算量：O(1)

## 間違えやすいところ

- 量の大小は関係ありません。

## 覚えておきたいこと

特別な場合を先に調べる。
