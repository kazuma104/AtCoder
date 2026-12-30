# ABC181 D - Hachi

[問題ページ](https://atcoder.jp/contests/abc181/tasks/abc181_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：8の倍数は下3桁**

## 問題の要約

1〜9 の数字の列を並べ替えて、8 の倍数を作れるか判定してください。

- 長さ ≤ 2×10^5

## 考え方

1000 は 8 の倍数なので、8 の倍数かどうかは**下3桁だけ**で決まります。

3桁の 8 の倍数（104, 112, ..., 992）を全部試し、その3つの数字が S の中に足りるかを調べます。0 は S にないので、0 を含むものは自動的に作れません。

S が1桁・2桁のときは、それぞれ1桁・2桁の 8 の倍数を調べます。

## 小さい例で確認

入力
```text
61
```

出力
```text
Yes
```

並べ替えた 16 が 8 の倍数です。

## コード

```python
from collections import Counter

S = input()
have = Counter(S)
length = min(3, len(S))
answer = "No"
for x in range(0, 10**length, 8):
    if len(str(x)) == length:
        need = Counter(str(x))
        if all(have[c] >= n for c, n in need.items()):
            answer = "Yes"
            break
print(answer)
```

計算量：O(|S|)

## 間違えやすいところ

- 1桁や2桁のときを忘れると、`8` や `16` で間違えます。

## 覚えておきたいこと

2, 4, 8 の倍数は、**下1桁、2桁、3桁**だけで決まる。
