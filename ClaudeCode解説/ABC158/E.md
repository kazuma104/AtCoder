# ABC158 E - Divisible Substring

[問題ページ](https://atcoder.jp/contests/abc158/tasks/abc158_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：後ろからの余り**

## 問題の要約

数字の文字列 S の、連続する部分で、素数 P で割り切れるものは何個ありますか。

- N ≤ 2×10^5、P ≤ 10^4

## 考え方

### 後ろからの数

i 文字目から最後までを数と見たものを `T_i` とします。i 文字目から j 文字目までの数を x とすると、

```
x × 10^(N−j) = T_i − T_{j+1}
```

P が 2 と 5 以外なら、10 の累乗は P と関係がないので、「x が P の倍数」と「**T_i と T_{j+1} の余りが同じ**」が同じ意味になります。

後ろから余りを計算し、同じ余りが今までに何個あったかを数えます。

### P が 2 か 5 のとき

割り切れるかどうかは、**最後の数字だけ**で決まります。i 文字目が P で割り切れるなら、始まりは i 通りあるので、i を足します。

## 小さい例で確認

入力
```text
4 3
3543
```

出力
```text
6
```

3, 354, 3543, 54, 543, 3 の6個です。

## コード

```python
N, P = map(int, input().split())
S = input()

ans = 0
if P == 2 or P == 5:
    for i, c in enumerate(S, start=1):
        if int(c) % P == 0:
            ans += i
else:
    count = [0] * P
    count[0] = 1  # 空の部分
    remainder = 0
    ten = 1  # 10 の累乗の余り
    for c in reversed(S):
        remainder = (remainder + int(c) * ten) % P
        ten = ten * 10 % P
        ans += count[remainder]
        count[remainder] += 1
print(ans)
```

計算量：O(N + P)

## 間違えやすいところ

- P = 2, 5 のときを分けないと、違う答えになります。

## 覚えておきたいこと

「部分文字列が割り切れる」は、**後ろからの余りが同じ組**を数える。
