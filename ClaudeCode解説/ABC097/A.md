# ABC097 A - Colorful Transceivers

[問題ページ](https://atcoder.jp/contests/abc097/tasks/abc097_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：直接か、間を通して**

## 問題の要約

A, B, C の 3 人が数直線の a, b, c にいて、距離が d 以内の 2 人は直接話せます。A と C が、直接、または B を通して話せるなら `Yes`、話せないなら `No` を出力してください。

## 考え方

条件を式にすると、

- A と C の距離が d 以内
- または、A と B が d 以内、**かつ** B と C が d 以内

## 小さい例で確認

入力
```text
4 7 9 3
```

出力
```text
Yes
```

A と C は 5 離れていますが、B を通せば 3 と 2 です。

## コード

```python
a, b, c, d = map(int, input().split())
direct = abs(a - c) <= d
via_b = abs(a - b) <= d and abs(b - c) <= d
print("Yes" if direct or via_b else "No")
```

計算量：O(1)

## 間違えやすいところ

- `and` と `or` がまざるときは、変数に分けるか、かっこをつけると安全です。

## 覚えておきたいこと

複雑な条件は、**名前をつけて分ける**。
