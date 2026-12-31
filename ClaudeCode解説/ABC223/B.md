# ABC223 B - String Shifting

[問題ページ](https://atcoder.jp/contests/abc223/tasks/abc223_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：回した文字列を全部作る**

## 問題の要約

文字列 S を左右に何回でも回せます。できる文字列のうち、辞書順で最小と最大を求めてください。

- |S| ≤ 1000

## 考え方

回してできる文字列は、切る場所で決まり、|S| 通りです。`S[i:] + S[:i]` で全部作り、最小と最大を取ります。

## 小さい例で確認

入力
```text
aaba
```

出力
```text
aaab
baaa
```

aaba, abaa, baaa, aaab の 4 通りです。

## コード

```python
S = input()
R = [S[i:] + S[:i] for i in range(len(S))]
print(min(R))
print(max(R))
```

計算量：O(|S|²)

## 間違えやすいところ

- 右へ回しても、できる文字列の種類は同じです。

## 覚えておきたいこと

回転は `S[i:] + S[:i]`。
