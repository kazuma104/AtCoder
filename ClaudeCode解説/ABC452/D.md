# ABC452 D - No-Subsequence Substring

[問題ページ](https://atcoder.jp/contests/abc452/tasks/abc452_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：T を含む一番短い部分の、左はしを覚える**

## 問題の要約

文字列 S の部分文字列（続いた部分）のうち、T を部分列（離れていてもよい）として含まないものの個数を求めてください。

- |S| ≤ 2×10^5、|T| ≤ 50

## 考え方

右はし r を決めます。左はし l を左にのばすほど、T を含みやすくなります。だから、「T を含むような、**一番右の l**」を求めれば、それより右の l が、全部答えに入ります。

`start[k]` = 「T の最初の k 文字を、部分列として含む部分の、左はしの最大」とします（まだなければ 0）。S の文字 c を1つ読むたびに、

- `T の k 文字目 = c` なら、`start[k] = start[k − 1]`（k = 1 なら、今の場所）

k の大きい方から更新すれば、同じ文字を2回使うことはありません。

r ごとに、`r − start[|T|]` 個を足します（場所は 1 から数える）。

## 小さい例で確認

入力
```text
abcab
ab
```

出力
```text
8
```

15 個のうち、ab を含むのは ab, abc, abca, abcab, bcab, cab, ab の 7 個です。

## コード

```python
def main():
    S = input()
    T = input()
    n = len(T)
    places = {c: [] for c in "abcdefghijklmnopqrstuvwxyz"}
    for k in range(n, 0, -1):  # 大きい方から
        places[T[k - 1]].append(k)
    start = [0] * (n + 1)
    ans = 0
    for r, c in enumerate(S, 1):
        start[0] = r
        for k in places[c]:
            start[k] = start[k - 1]
        ans += r - start[n]
    print(ans)


main()
```

計算量：O(|S| × |T|)

## 間違えやすいところ

- 更新の順番を小さい方からにすると、S の1文字を何回も使ってしまいます。

## 覚えておきたいこと

部分列を含む一番短い部分は、**「最初の k 文字」ごとに、左はしの最大**を持つ。
