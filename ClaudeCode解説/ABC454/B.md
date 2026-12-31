# ABC454 B - Mapping

[問題ページ](https://atcoder.jp/contests/abc454/tasks/abc454_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：服の種類の数で両方分かる**

## 問題の要約

N 人の着ている服の種類 F_i（1〜M）があります。

1. 全員が違う種類か
2. M 種類全部が、誰かに着られているか

をそれぞれ `Yes` か `No` で答えてください。

## 考え方

着られている種類の数を k とします。全員が違うなら k = N、全部着られているなら k = M です。

## 小さい例で確認

入力
```text
3 5
1 4 2
```

出力
```text
Yes
No
```

3 種類なので、人数と同じですが、5 には足りません。

## コード

```python
N, M = map(int, input().split())
k = len(set(input().split()))
print("Yes" if k == N else "No")
print("Yes" if k == M else "No")
```

計算量：O(N)

## 間違えやすいところ

- 2 つの質問は、別々に答えます。

## 覚えておきたいこと

「重なりなし」と「全部ある」は、**種類の数**で分かる。
