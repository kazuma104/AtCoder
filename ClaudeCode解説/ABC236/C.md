# ABC236 C - Route Map

[問題ページ](https://atcoder.jp/contests/abc236/tasks/abc236_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：集合で調べる**

## 問題の要約

普通列車が止まる駅 S_1〜S_N と、急行列車が止まる駅 T_1〜T_M があります。それぞれの駅に急行が止まるか答えてください。

- N ≤ 10^5

## 考え方

急行の駅の名前を**集合（set）**に入れておきます。S の駅が集合に入っているかを調べるのは、1回 O(1) です。

## 小さい例で確認

入力
```text
3 2
a b c
a c
```

出力
```text
Yes
No
Yes
```

b には止まりません。

## コード

```python
N, M = map(int, input().split())
S = input().split()
T = set(input().split())
for s in S:
    print("Yes" if s in T else "No")
```

計算量：O(N + M)

## 間違えやすいところ

- リストのまま `in` を使うと、最大で100億回の比較になります。

## 覚えておきたいこと

「入っているか」を何度も調べるなら、**集合**。
