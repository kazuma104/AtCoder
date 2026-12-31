# ABC218 A - Weather Forecast

[問題ページ](https://atcoder.jp/contests/abc218/tasks/abc218_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：N 文字目を見る**

## 問題の要約

7 日間の天気の文字列 S（`o` が晴れ、`x` が雨）があります。N 日後が晴れなら `Yes`、雨なら `No` を出力してください。

## 考え方

N 日後は N 文字目なので、`S[N − 1]` を調べます。

## 小さい例で確認

入力
```text
4
oooxoox
```

出力
```text
No
```

4 文字目は x です。

## コード

```python
N = int(input())
print("Yes" if input()[N - 1] == "o" else "No")
```

計算量：O(1)

## 間違えやすいところ

- `S[N]` では、1 日ずれます。

## 覚えておきたいこと

N 文字目は `[N - 1]`。
