# ABC298 B - Coloring Matrix

[問題ページ](https://atcoder.jp/contests/abc298/tasks/abc298_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：90 度ずつ回して調べる**

## 問題の要約

0 と 1 の N×N の表 A, B があります。A を 90 度ずつ何回か回して、「A が 1 の場所は、B も必ず 1」にできるなら `Yes`、できないなら `No` を出力してください。

- N ≤ 100

## 考え方

回し方は 4 通りです。それぞれで、全部のマスが `A ≤ B`（A が 1 なら B も 1）かを調べます。

90 度の回転は、`zip(*A[::-1])` で書けます。上下を逆にしてから、行と列を入れかえると、右回りの回転になります。

## 小さい例で確認

入力
```text
3
0 1 1
1 0 0
0 1 0
1 1 0
0 0 1
1 1 1
```

出力
```text
Yes
```

1 回回すと条件を満たします。

## コード

```python
N = int(input())
A = [tuple(map(int, input().split())) for _ in range(N)]
B = [tuple(map(int, input().split())) for _ in range(N)]
ok = False
for _ in range(4):
    if all(a <= b for r, s in zip(A, B) for a, b in zip(r, s)):
        ok = True
    A = list(zip(*A[::-1]))
print("Yes" if ok else "No")
```

計算量：O(N²)

## 間違えやすいところ

- B が 1 で A が 0 の場所は、あってもかまいません。

## 覚えておきたいこと

90 度の回転は `zip(*A[::-1])`。
