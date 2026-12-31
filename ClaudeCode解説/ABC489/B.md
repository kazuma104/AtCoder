# ABC489 B - Matchups

[問題ページ](https://atcoder.jp/contests/abc489/tasks/abc489_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい番号を前にそろえる**

## 問題の要約

M 回の試合で、人 A_i と人 B_i が対戦しました。対戦の組み合わせは何通りあったか求めてください（順番が逆でも同じ組）。

## 考え方

小さい番号を前にした組にそろえて、集合に入れます。集合の大きさが答えです。

## 小さい例で確認

入力
```text
3 3
1 2
2 1
2 3
```

出力
```text
2
```

1 と 2 の組は、2 回出ますが 1 通りです。

## コード

```python
N, M = map(int, input().split())
seen = set()
for _ in range(M):
    a, b = map(int, input().split())
    seen.add((min(a, b), max(a, b)))
print(len(seen))
```

計算量：O(M)

## 間違えやすいところ

- `(1, 2)` と `(2, 1)` は、そのままだと別のものになります。

## 覚えておきたいこと

順番のない組は、**小さい方を前にそろえる**。
