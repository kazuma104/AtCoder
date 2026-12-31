# ABC260 B - Better Students Are Needed!

[問題ページ](https://atcoder.jp/contests/abc260/tasks/abc260_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：基準を変えて3回並べる**

## 問題の要約

N 人の数学 A_i と英語 B_i の点があります。まだ合格していない人から、数学の高い順に X 人、次に英語の高い順に Y 人、次に合計の高い順に Z 人を合格にします（同点なら番号の小さい人）。合格者の番号を小さい順に出力してください。

- N ≤ 1000

## 考え方

3 回とも、することは同じです。「まだ合格していない人を、点の高い順、番号の小さい順に並べ、先頭から取る」。

`(−点, 番号)` を基準に並べると、点の高い順、同点なら番号の小さい順になります。点の決め方だけを変えて、3 回くり返します。

## 小さい例で確認

入力
```text
6 1 0 2
80 60 80 60 70 70
40 20 50 90 90 80
```

出力
```text
1
4
5
```

数学で 1、合計で 5 と 4 が選ばれます。

## コード

```python
N, X, Y, Z = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
total = [a + b for a, b in zip(A, B)]
passed = set()
for score, num in [(A, X), (B, Y), (total, Z)]:
    rest = [i for i in range(N) if i not in passed]
    rest.sort(key=lambda i: (-score[i], i))
    passed |= set(rest[:num])
for i in sorted(passed):
    print(i + 1)
```

計算量：O(N log N)

## 間違えやすいところ

- もう合格した人を、次の段階で数えないようにします。

## 覚えておきたいこと

「高い順、同点なら番号順」は **`(-点, 番号)`** で並べる。
