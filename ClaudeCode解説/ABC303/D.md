# ABC303 D - Shift vs. CapsLock

[問題ページ](https://atcoder.jp/contests/abc303/tasks/abc303_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ランプが ON か OFF かの2つの状態**

## 問題の要約

「a キーだけ（X ミリ秒）」「Shift + a（Y ミリ秒）」「CapsLock の切りかえ（Z ミリ秒）」で、a と A の文字列 S を入力します。最短の時間を求めてください。

- |S| ≤ 3×10^5

## 考え方

覚えておくのは、「今の CapsLock が OFF か ON か」だけです。それぞれについて、ここまで入力する最小の時間を持ちます。

次の文字を入力する前に、切りかえてもよいので、

```
off = min(off, on + Z)
on  = min(on, off + Z)
```

とします。その後、文字を入力します。

- 「a」：OFF なら X、ON なら Y
- 「A」：OFF なら Y、ON なら X

## 小さい例で確認

入力
```text
1 3 3
AAaA
```

出力
```text
9
```

切りかえて A, A（3+1+1）、Shift で a（3）、A（1）です。

## コード

```python
X, Y, Z = map(int, input().split())
off, on = 0, Z
for c in input():
    off, on = min(off, on + Z), min(on, off + Z)
    if c == "a":
        off += X
        on += Y
    else:
        off += Y
        on += X
print(min(off, on))
```

計算量：O(|S|)

## 間違えやすいところ

- 最初は OFF なので、ON の最初の値は Z です。

## 覚えておきたいこと

スイッチのある問題は、**スイッチの状態ごとの最小値**を持つ DP。
