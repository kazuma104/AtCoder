# ABC455 B - Spiral Galaxy

[問題ページ](https://atcoder.jp/contests/abc455/tasks/abc455_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1列にして逆から読む**

## 問題の要約

H×W の白黒のマス目の、長方形の部分で、点対称（180 度回しても同じ）のものは何個あるか求めてください。

- H, W ≤ 10

## 考え方

長方形は約 3000 個なので、全部調べます。

長方形を 1 行ずつつなげて 1 本の文字列にすると、180 度回したものは、その文字列を**逆から読んだもの**になります。だから、回文かどうかを調べればよいです。

## 小さい例で確認

入力
```text
2 2
#.
.#
```

出力
```text
5
```

1 マスのもの 4 つと、全体です。

## コード

```python
H, W = map(int, input().split())
S = [input() for _ in range(H)]
ans = 0
for a in range(H):
    for b in range(a + 1, H + 1):
        for c in range(W):
            for d in range(c + 1, W + 1):
                t = "".join(r[c:d] for r in S[a:b])
                if t == t[::-1]:
                    ans += 1
print(ans)
```

計算量：O(H³ W³)

## 間違えやすいところ

- 1 マスだけの長方形も、点対称です。

## 覚えておきたいこと

180 度の回転は、**つなげて逆から読む**のと同じ。
