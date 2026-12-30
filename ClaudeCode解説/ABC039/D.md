# ABC039 D - 画像処理高橋君

[問題ページ](https://atcoder.jp/contests/abc039/tasks/abc039_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：逆向きに復元**

## 問題の要約

白 `.` と黒 `#` の画像に「自分と周り8マスに1つでも黒があれば黒くする」という処理をした結果が与えられます。元の画像として考えられるものを1つ出力してください。なければ `impossible` です。

- H, W ≤ 100

## 考え方

### 元の画像で、黒にできる場所

元の画像で黒だったマスは、処理の後、**周り8マスも全部黒**になります。

逆にいうと、処理後の画像で自分か周りに白が1つでもあるマスは、元は**絶対に白**です。

### できるだけ黒くする

残りのマス（自分と周りが全部黒）は、元が黒でもかまいません。黒が多いほど処理後の黒を説明しやすいので、**全部黒**だったとします。

### 確かめる

作った画像に実際に処理をして、与えられた画像と同じになれば成功です。違えば、どうやっても作れないので `impossible` です。

## 小さい例で確認

入力
```text
3 4
###.
###.
###.
```

出力
```text
possible
##..
##..
##..
```

自分と周りが全部黒なのは、左の2列です（画像の外は無視します）。3列目は右隣が白なので、元は白です。左の2列を黒にして処理をすると、3列目まで黒になり、元の画像と一致します。

## コード

```python
H, W = map(int, input().split())
S = [input() for _ in range(H)]


def around(i, j):
    # 自分と周り8マスのうち、画像の中にあるもの
    return [(y, x) for y in range(max(0, i - 1), min(H, i + 2))
            for x in range(max(0, j - 1), min(W, j + 2))]


# 自分と周りが全部黒なら、元は黒だったことにする
original = [["#" if all(S[y][x] == "#" for y, x in around(i, j)) else "."
             for j in range(W)] for i in range(H)]

# 実際に処理をして確かめる
result = ["".join("#" if any(original[y][x] == "#" for y, x in around(i, j))
                  else "." for j in range(W)) for i in range(H)]

if result == S:
    print("possible")
    for row in original:
        print("".join(row))
else:
    print("impossible")
```

計算量：O(HW × 9)

## 間違えやすいところ

- 画像の外は、白でも黒でもありません。範囲の中だけを調べます。
- 答えは複数あることがあり、どれを出しても正解です。

## 覚えておきたいこと

復元の問題は、「**一番都合のよい候補**を作って、本当に元に戻るか確かめる」。
