# ABC109 B - Shiritori

[問題ページ](https://atcoder.jp/contests/abc109/tasks/abc109_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2つの決まりを確認する**

## 問題の要約

N 個の単語が、しりとりの決まりを守っているなら `Yes`、守っていないなら `No` を出力してください。決まりは、「同じ単語を 2 回言わない」「前の単語の最後の文字と、次の単語の最初の文字が同じ」です。

## 考え方

1. 全部違うか：`set` に入れて個数が減らないか
2. つながっているか：となり同士を順に調べる

両方が成り立てば `Yes` です。

## 小さい例で確認

入力
```text
4
hoge
english
hoge
enigma
```

出力
```text
No
```

hoge を 2 回言っています。

## コード

```python
N = int(input())
W = [input() for _ in range(N)]
unique = len(set(W)) == N
chain = all(W[i][-1] == W[i + 1][0] for i in range(N - 1))
print("Yes" if unique and chain else "No")
```

計算量：O(N)

## 間違えやすいところ

- 片方の決まりだけを調べないようにします。

## 覚えておきたいこと

となり同士を調べるときは、`range(N - 1)` で **i と i + 1**。
