# ABC408 B - Compression

[問題ページ](https://atcoder.jp/contests/abc408/tasks/abc408_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重なりを除いて並べる**

## 問題の要約

列 A の数を、重なりを除いて小さい順に並べ、個数と一緒に出力してください。

## 考え方

`sorted(set(A))` で求まります。

## 小さい例で確認

入力
```text
4
3 1 4 1
```

出力
```text
3
1 3 4
```

1 は 1 回だけです。

## コード

```python
N = int(input())
C = sorted(set(map(int, input().split())))
print(len(C))
print(*C)
```

計算量：O(N log N)

## 間違えやすいところ

- 文字列のまま並べると、`10` が `2` より前になります。

## 覚えておきたいこと

重なりを除いて並べるのは `sorted(set(…))`。
