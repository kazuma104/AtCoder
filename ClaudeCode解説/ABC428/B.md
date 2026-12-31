# ABC428 B - Most Frequent Substrings

[問題ページ](https://atcoder.jp/contests/abc428/tasks/abc428_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：部分文字列を数えて並べる**

## 問題の要約

長さ N の文字列に、長さ K の部分文字列がそれぞれ何回出るかを数えます。一番多い回数と、その回数の部分文字列を、辞書順に全部出力してください。

## 考え方

1. 始まりの場所を全部調べて、部分文字列を `Counter` で数える
2. 一番多い回数を求める
3. その回数のものを集めて並べ替える

## 小さい例で確認

入力
```text
9 3
ovowowovo
```

出力
```text
2
ovo owo
```

ovo は 1 文字目と 7 文字目からです。

## コード

```python
from collections import Counter

N, K = map(int, input().split())
S = input()
c = Counter(S[i:i + K] for i in range(N - K + 1))
m = max(c.values())
print(m)
print(*sorted(t for t in c if c[t] == m))
```

計算量：O(NK + N log N)

## 間違えやすいところ

- `S.count(t)` は、重なっているものを数えないので使えません。

## 覚えておきたいこと

重なりも数えるときは、**始まりの場所を全部**見る。
