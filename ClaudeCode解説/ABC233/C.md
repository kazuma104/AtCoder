# ABC233 C - Product

[問題ページ](https://atcoder.jp/contests/abc233/tasks/abc233_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：積ごとの個数を数える**

## 問題の要約

N 個の袋から1つずつボールを取り、書かれた数の積がちょうど X になる取り方は何通りですか。

- 取り方は全部で 10^5 通り以下

## 考え方

取り方が 10^5 通り以下なので、全部試せます。

「今までの袋での積 → 取り方の数」を**辞書**で持ち、袋を1つずつ加えていくと簡単です。

## 小さい例で確認

入力
```text
2 40
3 1 8 4
2 10 5
```

出力
```text
2
```

4×10 と 8×5 です。

## コード

```python
N, X = map(int, input().split())
ways = {1: 1}
for _ in range(N):
    balls = list(map(int, input().split()))[1:]
    new = {}
    for p, w in ways.items():
        for a in balls:
            if p * a <= X:
                new[p * a] = new.get(p * a, 0) + w
    ways = new
print(ways.get(X, 0))
```

計算量：O(取り方の数)

## 間違えやすいところ

- 同じ数が書かれていても、違うボールとして数えます。

## 覚えておきたいこと

取り方が少ないなら、**途中の結果を辞書でまとめながら**全部試す。
