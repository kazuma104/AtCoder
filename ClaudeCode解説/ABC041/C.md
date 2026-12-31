# ABC041 C - 背の順

[問題ページ](https://atcoder.jp/contests/abc041/tasks/abc041_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：番号つきの並べ替え**

## 問題の要約

N 人の身長が出席番号順に与えられます。背の高い順に、出席番号を出力してください。

- N ≤ 10^5

## 考え方

身長だけを並べ替えると、誰の身長だったか分からなくなります。

そこで、並べ替えるのは**出席番号**にして、比べる基準に身長を使います。Python では `sorted` の `key` で、何を基準に並べるかを指定できます。

```
sorted(番号のリスト, key=番号 → 身長, reverse=True)
```

## 小さい例で確認

入力
```text
3
140 180 160
```

出力
```text
2
3
1
```

高い順に 180（2番）、160（3番）、140（1番）です。

## コード

```python
N = int(input())
a = list(map(int, input().split()))

order = sorted(range(N), key=lambda i: a[i], reverse=True)
for i in order:
    print(i + 1)
```

計算量：O(N log N)

## 間違えやすいところ

- 番号は1から始まるので、出力のときに1を足します。

## 覚えておきたいこと

「並べた後の**元の番号**」が必要なら、番号を `key` つきで並べる。
