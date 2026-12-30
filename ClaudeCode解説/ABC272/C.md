# ABC272 C - Max Even

[問題ページ](https://atcoder.jp/contests/abc272/tasks/abc272_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：偶数同士か、奇数同士**

## 問題の要約

数列 A から違う2つを選んで足した数のうち、偶数で一番大きいものを答えてください（なければ −1）。

- N ≤ 2×10^5

## 考え方

足して偶数になるのは、

- 偶数 + 偶数
- 奇数 + 奇数

のどちらかだけです。だから、A を偶数と奇数に分けて、それぞれの中で**大きい方から2つ**を足します。大きい方が答えです。

どちらも2個以上なければ −1 です。

## 小さい例で確認

入力
```text
4
3 8 5 2
```

出力
```text
10
```

8 + 2 = 10、3 + 5 = 8 です。

## コード

```python
N = int(input())
A = sorted(map(int, input().split()), reverse=True)
ans = -1
for r in (0, 1):
    group = [a for a in A if a % 2 == r]
    if len(group) >= 2:
        ans = max(ans, group[0] + group[1])
print(ans)
```

計算量：O(N log N)

## 間違えやすいところ

- 0 も偶数です。

## 覚えておきたいこと

和の偶奇の条件は、**偶数と奇数のグループに分けて**考える。
