# ABC435 B - No-Divisible Range

[問題ページ](https://atcoder.jp/contests/abc435/tasks/abc435_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：区間を全部調べる**

## 問題の要約

長さ N の列の区間 (l, r) のうち、区間のどの数も、区間の合計の約数でないものは何個あるか求めてください。

- N ≤ 50

## 考え方

区間は約 1300 個で、長さは 50 以下です。全部の区間で、合計がそれぞれの数で割り切れるかを調べても、とても軽い計算です。

## 小さい例で確認

入力
```text
3
2 3 4
```

出力
```text
2
```

2 + 3 = 5 と 3 + 4 = 7 は、どれでも割り切れません。全体の 9 は 3 で割り切れます。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
ans = 0
for l in range(N):
    for r in range(l, N):
        B = A[l:r + 1]
        s = sum(B)
        if all(s % b != 0 for b in B):
            ans += 1
print(ans)
```

計算量：O(N³)

## 間違えやすいところ

- 長さ 1 の区間は、自分自身で割り切れるので、いつも数えません。

## 覚えておきたいこと

区間を全部調べるのは、**l と r の 2 重のくり返し**。
