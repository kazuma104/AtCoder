# ABC201 C - Secret Number

[問題ページ](https://atcoder.jp/contests/abc201/tasks/abc201_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：10000通りを全部調べる**

## 問題の要約

4桁の暗証番号について、数字ごとに「必ず含む(o)」「含まない(x)」「不明(?)」が分かっています。あり得る番号は何通りですか。

## 考え方

0000〜9999 の10000通りしかないので、全部調べます。

それぞれの番号について、数字 0〜9 ごとに、

- `o` なのに含まれていない → だめ
- `x` なのに含まれている → だめ

を確認します。

## 小さい例で確認

入力
```text
oooxxxxxxx
```

出力
```text
36
```

0,1,2 を全部含む4桁は、1つが2回出るので 3 × 12 = 36 通りです。

## コード

```python
S = input()
count = 0
for x in range(10000):
    digits = f"{x:04}"  # 4桁にそろえる
    ok = True
    for i, c in enumerate(S):
        if c == "o" and str(i) not in digits:
            ok = False
        if c == "x" and str(i) in digits:
            ok = False
    if ok:
        count += 1
print(count)
```

計算量：O(10^4 × 10)

## 間違えやすいところ

- 先頭が 0 の番号もあるので、4桁にそろえてから調べます。

## 覚えておきたいこと

候補が少なければ、**全部調べる**のが一番簡単。
