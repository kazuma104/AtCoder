# ABC354 B - AtCoder Janken 2

[問題ページ](https://atcoder.jp/contests/abc354/tasks/abc354_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：名前順に番号をつける**

## 問題の要約

N 人の名前とレートがあります。名前の辞書順に 0 から番号をつけます。レートの合計を N で割った余りの番号の人が勝ちます。勝者の名前を求めてください。

## 考え方

名前だけを並べ替えたリストを作り、`合計 % N` 番目を取り出します。

## 小さい例で確認

入力
```text
3
takahashi 2
aoki 6
snuke 5
```

出力
```text
snuke
```

合計 13 を 3 で割った余りは 1 です。

## コード

```python
N = int(input())
names = []
total = 0
for _ in range(N):
    s, c = input().split()
    names.append(s)
    total += int(c)
print(sorted(names)[total % N])
```

計算量：O(N log N)

## 間違えやすいところ

- レートの順に並べるのではありません。

## 覚えておきたいこと

文字列の `sorted` は**辞書順**。
