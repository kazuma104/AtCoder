# ABC373 B - 1D Keyboard

[問題ページ](https://atcoder.jp/contests/abc373/tasks/abc373_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：A から順に場所をたどる**

## 問題の要約

26 個のキーが、文字列 S の順に並んでいます。A から Z まで順に押すとき、指の動く距離の合計を求めてください。

## 考え方

文字ごとの場所を調べ、アルファベットでとなりの文字同士の距離を足します。

## 小さい例で確認

入力
```text
ABCDEFGHIJKLMNOPQRSTUVWXYZ
```

出力
```text
25
```

1 ずつ 25 回動きます。

## コード

```python
S = input()
pos = [S.index(c) for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"]
print(sum(abs(pos[i + 1] - pos[i]) for i in range(25)))
```

計算量：O(1)

## 間違えやすいところ

- S のとなりではなく、アルファベットのとなりです。

## 覚えておきたいこと

まず**文字 → 場所**の表を作る。
