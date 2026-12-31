# ABC378 B - Garbage Collection

[問題ページ](https://atcoder.jp/contests/abc378/tasks/abc378_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：次に余りが合う日**

## 問題の要約

N 種類のゴミがあり、種類 i は「日付を q_i で割った余りが r_i」の日に集められます。Q 回、d 日に出た種類 t のゴミが、次に（同じ日を含む）集められる日を答えてください。

## 考え方

d 日から、あと何日待てばよいかを考えます。余りを `d % q` から r にするには、`(r − d) % q` 日進めばよいです。Python の `%` は、マイナスでも 0 以上になるので、そのまま使えます。

## 小さい例で確認

入力
```text
2
7 3
4 2
5
1 1
1 3
1 4
1 15
2 7
```

出力
```text
3
3
10
17
10
```

4 日の次に 7 で割って 3 余るのは 10 日です。

## コード

```python
N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
for _ in range(int(input())):
    t, d = map(int, input().split())
    q, r = P[t - 1]
    print(d + (r - d) % q)
```

計算量：O(N + Q)

## 間違えやすいところ

- 1 日ずつ進めると、10^9 日かかることがあります。

## 覚えておきたいこと

次に余りが r になるまでは `(r − 今) % q`。
