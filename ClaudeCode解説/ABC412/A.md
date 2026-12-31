# ABC412 A - Task Failed Successfully

[問題ページ](https://atcoder.jp/contests/abc412/tasks/abc412_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：目標をこえた日**

## 問題の要約

N 日の目標 A_i と、実際の数 B_i があります。目標より多かった日の数を求めてください。

## 考え方

`B > A` の日を数えます。

## 小さい例で確認

入力
```text
4
2 8
5 5
5 4
6 7
```

出力
```text
2
```

1 日目と 4 日目です。

## コード

```python
ans = 0
for _ in range(int(input())):
    A, B = map(int, input().split())
    if B > A:
        ans += 1
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- ちょうど目標通りの日は数えません。

## 覚えておきたいこと

「より多い」は `>`。
