# ABC242 G - Range Pairing Query

[問題ページ](https://atcoder.jp/contests/abc242/tasks/abc242_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：Mo のアルゴリズム**

## 問題の要約

人が並び、服の色は A_i です。l〜r 番目の人の中で、同じ色の2人のペアは最大何組作れますか（質問は Q 個）。

- N ≤ 10^5、Q ≤ 10^6

## 考え方

ペアの数は、色ごとの「人数 ÷ 2」の合計です。

### 範囲を少しずつ動かす

今の範囲の答えが分かっていれば、端に1人加えたり除いたりするのは簡単です。色ごとに「人数が奇数か」だけを覚えておき、

- 加える：奇数だったら、ペアが1つ増える
- 除く：偶数だったら、ペアが1つ減る

### 質問の順番を工夫する

質問の順番を並べ替えて、端を動かす回数を少なくします。l を B 個ごとのブロックに分け、

- ブロックごとにまとめる
- 同じブロックの中では、r の順にする（1つおきに逆順にすると、さらに少なくなる）

こうすると、動かす回数は合計で約1億回になります。これを **Mo のアルゴリズム**といいます。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5
1 2 1 2 1
2
1 5
2 4
```

出力
```text
2
1
```

1〜5 番目は、1 が3人、2 が2人で 1 + 1 = 2 組です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:N + 1]
    Q = data[N + 1]
    WIDTH = max(1, int(N * 1.7 / Q**0.5))  # ブロックの大きさ
    # (ブロック, r, 番号) を1つの整数にまとめて並べる
    keys = []
    for i in range(Q):
        l = data[N + 2 + 2 * i] - 1
        r = data[N + 3 + 2 * i]
        block = l // WIDTH
        if block % 2 == 1:
            r = N - r  # 1つおきに r を大きい順にする
        keys.append((block * (N + 1) + r) * Q + i)
    keys.sort()

    odd = bytearray(N + 1)  # 色ごとに、人数が奇数なら 1
    ans = [0] * Q
    left = right = 0  # 今の範囲は left 〜 right-1
    pairs = 0
    for key in keys:
        i = key % Q
        l = data[N + 2 + 2 * i] - 1
        r = data[N + 3 + 2 * i]
        while left > l:  # 左に加える
            left -= 1
            c = A[left]
            x = odd[c]
            pairs += x
            odd[c] = 1 - x
        while right < r:  # 右に加える
            c = A[right]
            x = odd[c]
            pairs += x
            odd[c] = 1 - x
            right += 1
        while left < l:  # 左から除く
            c = A[left]
            x = 1 - odd[c]
            pairs -= x
            odd[c] = x
            left += 1
        while right > r:  # 右から除く
            right -= 1
            c = A[right]
            x = 1 - odd[c]
            pairs -= x
            odd[c] = x
        ans[i] = pairs
    print("\n".join(map(str, ans)))


main()
```

計算量：O(N√Q + Q log Q)

## 間違えやすいところ

- 加えるのを先に、除くのを後にすると、範囲の長さがマイナスになりません。

## 覚えておきたいこと

「端を1つ動かすのは簡単」な区間の質問は、**Mo のアルゴリズム**。
