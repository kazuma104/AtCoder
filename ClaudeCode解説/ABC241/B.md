# ABC241 B - Pasta

[問題ページ](https://atcoder.jp/contests/abc241/tasks/abc241_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：使ったら減らす**

## 問題の要約

長さ A_i の麺が N 本あります。M 日間、毎日ちょうど長さ B_i の麺を 1 本食べます。全部の日で食べられるなら `Yes`、できないなら `No` を出力してください。

- N, M ≤ 1000

## 考え方

長さごとの本数を数えておき、食べるたびに 1 減らします。残っていない日があれば `No` です。

`Counter` は、ない長さの本数を 0 と返すので、そのまま調べられます。

## 小さい例で確認

入力
```text
3 2
1 1 3
3 1
```

出力
```text
Yes
```

3 と 1 の麺があります。

## コード

```python
from collections import Counter

N, M = map(int, input().split())
c = Counter(input().split())
ok = True
for b in input().split():
    if c[b] == 0:
        ok = False
    c[b] -= 1
print("Yes" if ok else "No")
```

計算量：O(N + M)

## 間違えやすいところ

- 「あるかどうか」だけを調べると、同じ麺を 2 回食べてしまいます。

## 覚えておきたいこと

使うとなくなるものは、**個数を減らして**管理する。
