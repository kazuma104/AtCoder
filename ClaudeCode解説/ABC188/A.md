# ABC188 A - Three-Point Shot

[問題ページ](https://atcoder.jp/contests/abc188/tasks/abc188_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：差が 3 より小さいか**

## 問題の要約

得点が X 対 Y（違う点）です。負けているチームが 3 点入れて逆転できるなら `Yes`、できないなら `No` を出力してください。

## 考え方

差が 3 より小さければ逆転できます。ちょうど 3 だと同点です。

## 小さい例で確認

入力
```text
3 5
```

出力
```text
Yes
```

差は 2 です。

## コード

```python
X, Y = map(int, input().split())
print("Yes" if abs(X - Y) < 3 else "No")
```

計算量：O(1)

## 間違えやすいところ

- 同点は、勝ちこしたことになりません。

## 覚えておきたいこと

差は `abs(X - Y)`。
