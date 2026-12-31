# ABC031 D - 語呂合わせ

[問題ページ](https://atcoder.jp/contests/abc031/tasks/abc031_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：深さ優先探索**

## 問題の要約

数字 1〜K に、それぞれ長さ1〜3の文字列が対応しています。「数字の列」と「それを文字列に変えたもの」の組が N 個与えられます。対応する文字列を1組答えてください。

- K ≤ 9、N ≤ 50

## 考え方

### 長さが決まれば中身も決まる

各数字の文字列の長さは1〜3の3通りです。長さを決めると、与えられた文字列のどの部分に当たるかが分かり、中身も決まります。

### 前から順に試す

最初の組から、数字を1つずつ見ていきます。

- その数字の文字列が**もう決まっている** → 今の位置の文字と合うか確認する。合わなければ失敗
- **まだ決まっていない** → 長さ1, 2, 3 を順に試す。だめなら元に戻して、次の長さを試す

全部の組を最後まで確認できたら完成です。長さの組は最大 3^9 = 19683 通りで、途中で合わないものはすぐにやめるので、十分速く終わります。

## 小さい例で確認

入力
```text
2 2
12 abc
21 cab
```

出力
```text
ab
c
```

1 を `ab`、2 を `c` にすると、12 は `abc`、21 は `cab` になります。1 を `a` にすると 2 は `bc` で、21 は `bca` となり合いません。

## コード

```python
K, N = map(int, input().split())
pairs = [input().split() for _ in range(N)]
word = [None] * (K + 1)  # word[d] = 数字 d に対応する文字列


def search(i, p, q):
    # i 番目の組の、p 個目の数字・文字列の q 文字目から先を調べる
    if i == N:
        return True
    v, w = pairs[i]
    if p == len(v):
        return q == len(w) and search(i + 1, 0, 0)
    d = int(v[p])
    if word[d] is not None:
        return w.startswith(word[d], q) and search(i, p + 1, q + len(word[d]))
    for length in range(1, 4):
        if q + length > len(w):
            break
        word[d] = w[q:q + length]
        if search(i, p + 1, q + length):
            return True
        word[d] = None  # 失敗したので元に戻す
    return False


search(0, 0, 0)
for d in range(1, K + 1):
    print(word[d])
```

計算量：O(3^K × 文字列の長さの合計) 以下

## 間違えやすいところ

- 失敗したら、決めた文字列を `None` に**戻す**必要があります。
- 文字列が余った場合も失敗です。最後に長さが合うかを確認します。
- 答えが複数あるときは、どれを出しても正解です。

## 覚えておきたいこと

「仮に決めて進み、だめなら戻る」探索を**バックトラック**という。
