# ABC140 B - Buffet

[問題ページ](https://atcoder.jp/contests/abc140/tasks/abc140_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：続けて食べたかを調べる**

## 問題の要約

N 種類の料理を A_1, A_2, … の順に食べました。料理 i を食べると満足度 B_i、料理 i の直後に料理 i + 1 を食べると、さらに C_i を得ます。合計を求めてください。

- N ≤ 20

## 考え方

全種類を 1 回ずつ食べるので、B の合計は必ず得ます。

次に、食べた順でとなり合う 2 つを見て、`次 = 前 + 1` なら、C の（前の番号）を足します。

## 小さい例で確認

入力
```text
3
3 1 2
2 5 4
3 6
```

出力
```text
14
```

11 に、1 → 2 の C_1 = 3 を足します。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
C = list(map(int, input().split()))
ans = sum(B)
for i in range(N - 1):
    if A[i + 1] == A[i] + 1:
        ans += C[A[i] - 1]
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- C の番号は、食べた順番 i ではなく、料理の番号 A_i です。

## 覚えておきたいこと

**何の番号か**を、いつも確かめる。
