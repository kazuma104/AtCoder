# ABC429 A - Too Many Requests

[問題ページ](https://atcoder.jp/contests/abc429/tasks/abc429_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：i と M をくらべる**

## 問題の要約

N 行出力します。i 行目は、i ≤ M なら `OK`、そうでなければ `Too Many Requests` です。

## 考え方

1 から N までくり返し、条件で分けます。

## 小さい例で確認

入力
```text
5 3
```

出力
```text
OK
OK
OK
Too Many Requests
Too Many Requests
```

4 行目からは M をこえます。

## コード

```python
N, M = map(int, input().split())
for i in range(1, N + 1):
    print("OK" if i <= M else "Too Many Requests")
```

計算量：O(N)

## 間違えやすいところ

- M が N より大きいこともあります。出力は N 行です。

## 覚えておきたいこと

行ごとに条件で変えるのは `for` と `if`。
