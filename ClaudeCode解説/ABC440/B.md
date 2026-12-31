# ABC440 B - Trifecta

[問題ページ](https://atcoder.jp/contests/abc440/tasks/abc440_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：番号を時間の順に並べる**

## 問題の要約

N 頭の馬のゴールまでの時間（全部違う）があります。1, 2, 3 着の馬の番号を出力してください。

## 考え方

番号のリストを、時間の短い順に並べ、先頭の 3 つを出力します。

## 小さい例で確認

入力
```text
4
100 110 105 95
```

出力
```text
4 1 3
```

95, 100, 105 の順です。

## コード

```python
N = int(input())
T = list(map(int, input().split()))
print(*sorted(range(1, N + 1), key=lambda i: T[i - 1])[:3])
```

計算量：O(N log N)

## 間違えやすいところ

- 時間ではなく、番号を出力します。

## 覚えておきたいこと

番号を並べるのは `sorted(range(…), key=…)`。
