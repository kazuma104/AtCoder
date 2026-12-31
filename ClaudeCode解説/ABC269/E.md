# ABC269 E - Last Rook

[問題ページ](https://atcoder.jp/contests/abc269/tasks/abc269_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行と列を別々に二分探索**

## 問題の要約

N×N の盤に、行も列も重ならないように N−1 個のルークが置かれています。「長方形の範囲にあるルークの個数」を20回まで質問して、最後の1個を置けるマスを答えてください。

- N ≤ 1000

## 考え方

ルークのない行が1つ、ルークのない列が1つあります。その交わるマスに置けます。

### 行を探す

「1〜m 行目の全部の列」を聞くと、答えは、

- m 個 → 1〜m 行目には全部ルークがある。空の行は m より後ろ
- m−1 個 → 空の行は 1〜m の中

だから、**二分探索**で範囲を半分にしていけます。1000 行なら 10回で見つかります（2^10 = 1024）。

列も同じように10回で見つかるので、合わせて20回です。

対話の問題なので、出力するたびに `flush=True` を付けます。

## 小さい例で確認

```text
（省略）
```

対話しながら進む問題なので、決まった入力の例はありません。

## コード

```python
N = int(input())


def ask(a, b, c, d):
    print("?", a, b, c, d, flush=True)
    return int(input())


def search(count):  # count(m) = 1 〜 m 番目にあるルークの数
    low, high = 1, N  # 空の行（列）は low 〜 high の中
    while low < high:
        m = (low + high) // 2
        if count(m) == m:
            low = m + 1
        else:
            high = m
    return low


row = search(lambda m: ask(1, m, 1, N))
col = search(lambda m: ask(1, N, 1, m))
print("!", row, col, flush=True)
```

計算量：質問は 2 × ⌈log₂ N⌉ 回

## 間違えやすいところ

- flush をしないと、質問が相手に届かず、時間切れになることがあります。

## 覚えておきたいこと

「1つだけ足りない場所」は、**個数を聞いて二分探索**。
