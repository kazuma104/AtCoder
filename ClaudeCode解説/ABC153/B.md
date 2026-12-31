# ABC153 B - Common Raccoon vs Monster

[問題ページ](https://atcoder.jp/contests/abc153/tasks/abc153_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部使った合計**

## 問題の要約

体力 H のモンスターに、N 種類の技（ダメージ A_i）を、それぞれ 1 回まで使えます。勝てるなら `Yes`、勝てないなら `No` を出力してください。

## 考え方

全部の技を使うのが一番強いので、合計が H 以上かを調べます。

## 小さい例で確認

入力
```text
10 3
4 5 6
```

出力
```text
Yes
```

15 は 10 以上です。

## コード

```python
H, N = map(int, input().split())
print("Yes" if sum(map(int, input().split())) >= H else "No")
```

計算量：O(N)

## 間違えやすいところ

- ちょうど 0 になるときも勝ちです。

## 覚えておきたいこと

「できるか」は、**一番有利な場合**で調べる。
