# ABC190 B - Magic 3

[問題ページ](https://atcoder.jp/contests/abc190/tasks/abc190_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1つでも合えばよい**

## 問題の要約

N 種類の呪文に、時間 X_i と威力 Y_i があります。時間が S 秒より短く、威力が D より大きいものが 1 つでもあれば `Yes`、なければ `No` を出力してください。

## 考え方

1 つずつ、2 つの条件を両方満たすかを調べます。1 つでも見つかれば `Yes` です。

## 小さい例で確認

入力
```text
4 9 9
5 5
15 5
5 15
15 15
```

出力
```text
Yes
```

3 番目の呪文は、時間 5、威力 15 です。

## コード

```python
N, S, D = map(int, input().split())
ok = False
for _ in range(N):
    X, Y = map(int, input().split())
    if X < S and Y > D:
        ok = True
print("Yes" if ok else "No")
```

計算量：O(N)

## 間違えやすいところ

- 時間がちょうど S、威力がちょうど D のものは使えません。

## 覚えておきたいこと

「1 つでもあれば」は、**見つけたら印をつける**。
