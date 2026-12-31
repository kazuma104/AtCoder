# ABC448 B - Pepper Addiction

[問題ページ](https://atcoder.jp/contests/abc448/tasks/abc448_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残りから使えるだけ使う**

## 問題の要約

M 種類のコショウが C_j グラムずつあります。N 個の料理には、それぞれ種類 A_i だけを、最大 B_i グラムかけられます。かけられる合計の最大を求めてください。

## 考え方

種類ごとに別々に考えられます。料理を順に見て、`min(B_i, 残り)` だけかけ、残りを減らします。どの料理にかけても 1 グラムは 1 グラムなので、順番は関係ありません。

## 小さい例で確認

入力
```text
3 2
10 5
1 6
1 8
2 3
```

出力
```text
13
```

種類 1 は 6 + 4、種類 2 は 3 です。

## コード

```python
N, M = map(int, input().split())
C = list(map(int, input().split()))
ans = 0
for _ in range(N):
    a, b = map(int, input().split())
    x = min(b, C[a - 1])
    C[a - 1] -= x
    ans += x
print(ans)
```

計算量：O(N + M)

## 間違えやすいところ

- 種類をまたいで使うことはできません。

## 覚えておきたいこと

使える量は `min(ほしい量, 残り)`。
