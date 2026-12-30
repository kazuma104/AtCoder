# ABC449 C - Comfortable Distance

[問題ページ](https://atcoder.jp/contests/abc449/tasks/abc449_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字ごとの個数を、窓を動かしながら持つ**

## 問題の要約

文字列 S について、`S_i = S_j` かつ `L ≤ j − i ≤ R` となる組 (i, j) の個数を求めてください。

- N ≤ 5×10^5

## 考え方

j を決めると、i は `j − R` から `j − L` までです。この範囲（窓）の中にある、S_j と同じ文字の個数を足します。

j が 1 進むと、窓も 1 つ右にずれます。

- 新しく `j − L` 番目が入る
- `j − R − 1` 番目が出る

文字ごとの個数を持っておけば、どちらも O(1) です。

## 小さい例で確認

入力
```text
6 2 3
abaaba
```

出力
```text
5
```

(1,3), (4,6), (1,4), (2,5), (3,6)（どれも同じ文字で、差が 2 か 3）です。

## コード

```python
N, L, R = map(int, input().split())
S = input()
count = dict.fromkeys(S, 0)
ans = 0
for j in range(L, N):
    count[S[j - L]] += 1
    if j - R - 1 >= 0:
        count[S[j - R - 1]] -= 1
    ans += count[S[j]]
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- 先に入れてから出すと、L = R のときも正しく動きます。

## 覚えておきたいこと

「差が L 以上 R 以下」の組は、**片方を決めて、もう片方の範囲を窓**にする。
