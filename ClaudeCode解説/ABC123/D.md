# ABC123 D - Cake 123

[問題ページ](https://atcoder.jp/contests/abc123/tasks/abc123_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：上位だけを調べる**

## 問題の要約

3種類のケーキが X, Y, Z 個あり、1つずつ選びます。おいしさの合計が大きい順に、K 番目まで出力してください。

- X, Y, Z ≤ 1000、K ≤ 3000

## 考え方

組は最大 10^9 通りあり、全部は調べられません。

それぞれを**おいしい順**に並べます。A の i 番目、B の j 番目、C の k 番目（1始まり）を選んだとき、それ以上においしい組は、少なくとも `i × j × k` 個あります（i 番以内、j 番以内、k 番以内の全部の組。自分を含む）。

だから、`i × j × k > K` の組は、上位 K 個に入らなくてもかまいません。

`i × j × k ≤ K` の組だけを集めると、K = 3000 でも約11万個で済みます。並べ替えて、上位 K 個を出力します。

## 小さい例で確認

入力
```text
2 2 2 3
5 1
4 2
3 3
```

出力
```text
12
12
10
```

5+4+3 が2通りで 12, 12。次は 5+2+3 = 10 です。

## コード

```python
X, Y, Z, K = map(int, input().split())
A = sorted(map(int, input().split()), reverse=True)
B = sorted(map(int, input().split()), reverse=True)
C = sorted(map(int, input().split()), reverse=True)

sums = []
for i, a in enumerate(A, start=1):
    for j, b in enumerate(B, start=1):
        if i * j > K:
            break
        for k, c in enumerate(C, start=1):
            if i * j * k > K:
                break
            sums.append(a + b + c)
sums.sort(reverse=True)
print("\n".join(map(str, sums[:K])))
```

計算量：O(K log² K)

## 間違えやすいところ

- `break` を使わずに全部のループを回すと、10^9 回になります。

## 覚えておきたいこと

「上位 K 個」では、**絶対に入らなくてよいもの**を先に除く。
