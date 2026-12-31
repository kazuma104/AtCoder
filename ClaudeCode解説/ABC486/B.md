# ABC486 B - Player Substitution

[問題ページ](https://atcoder.jp/contests/abc486/tasks/abc486_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：集合に出し入れする**

## 問題の要約

出場している N 人の背番号があります。M 回、出場中の X_i と控えの Y_i が交代します。最後に出場している選手の背番号を、小さい順に出力してください。

## 考え方

出場中の番号を集合に入れ、交代のたびに X を消して Y を入れます。最後に並べ替えて出力します。

## 小さい例で確認

入力
```text
3 2
5 2 9
2 7
7 1
```

出力
```text
1 5 9
```

2 → 7 → 1 と交代します。

## コード

```python
N, M = map(int, input().split())
A = set(map(int, input().split()))
for _ in range(M):
    x, y = map(int, input().split())
    A.remove(x)
    A.add(y)
print(*sorted(A))
```

計算量：O(N log N + M)

## 間違えやすいところ

- 文字列のまま並べると、`10` が `9` より前になります。

## 覚えておきたいこと

出入りは、集合の `add` と `remove`。
